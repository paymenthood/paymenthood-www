// Writes the merchant API reference's data, _data/developer/merchant_api.json, from PaymentHood's OpenAPI document, so
// /developer/api/ shows the API as released: its operations, their parameters and bodies, and every type they use. The
// words around them (what an operation does, what a field means) are in _data/developer/merchant_api_notes.yml, keyed by
// operation id and type name, and are not touched here.
//
//   node scripts/developer-api.mjs [path to PaymentHood.Merchant.Api.json]
//
// The default path is the PaymentHood repository beside this one. Run it after every release of the merchant API and
// read what it reports: an operation or a type without a note, and a note whose operation is gone.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const source = resolve(process.argv[2] ??
  join(root, '..', 'PaymentHood', 'src', 'PaymentHood.Merchant.Client', 'PaymentHood.Merchant.Api.json'));
const target = join(root, '_data', 'developer', 'merchant_api.json');
const notesFile = join(root, '_data', 'developer', 'merchant_api_notes.yml');

// Operations a shop does not call, left out of the reference; the page says why, from the notes' left_out. None
// since GrayMint.Authorization 6.0.1, with which only the console API serves sign-in (2026-12-03).
const leftOutTags = new Set();
const leftOutOperations = new Set();

// The order a reader looks for them in; an operation added later comes after these, in the document's order.
const order = [
  'Payments_CreatePayment', 'Payments_CreateByHostedPage', 'Payments_CreateByProviderHostedPage',
  'Payments_CreateByAutoPayment', 'Payments_Get', 'Payments_GetByReferenceId', 'Payments_Capture', 'Payments_Cancel',
  'Payments_Refund', 'Payments_Recheck',
  'Customers_Create', 'Customers_Get', 'Customers_List', 'Customers_UpdateCustomer', 'Customers_GetCustomerPanelLink',
  'Customers_GetCustomerPaymentMethods', 'Customers_GetCustomerPaymentMethod', 'External_GetCustomerPaymentMethodsEx',
  'Customers_SetDefaultPaymentMethod', 'Customers_RemovePaymentMethod', 'Customers_RemoveAutoPayment',
  'PaymentsV2_Create', 'PaymentsV2_Get', 'PaymentsV2_List', 'PaymentsV2_Capture', 'PaymentsV2_Cancel', 'PaymentsV2_ReleaseHold',
  'PaymentsV2_Reconcile', 'RefundsV2_Create', 'RefundsV2_List', 'RefundsV2_Get', 'CheckoutSessionsV2_Create',
  'CheckoutSessionsV2_Get',
  'PaymentProfilesV2_List'
];

const doc = JSON.parse(readFileSync(source, 'utf8').replace(/^﻿/, ''));
const schemas = doc.components?.schemas ?? {};
const refName = ref => ref.split('/').pop();

// A schema as the page shows it: a type's name to link to, or a primitive with its format, and whether null is allowed.
function describe(schema) {
  if (!schema) return { type: 'object', ref: null, array: false, nullable: false };
  if (schema.$ref) return { type: refName(schema.$ref), ref: refName(schema.$ref), array: false, nullable: false };

  const variants = schema.oneOf ?? schema.anyOf;
  if (variants) {
    const nullable = variants.some(v => v.type === 'null');
    const rest = variants.filter(v => v.type !== 'null');
    const inner = rest.length === 1 ? describe(rest[0]) : { type: rest.map(v => describe(v).type).join(' | '), ref: null, array: false };
    return { ...inner, nullable: nullable || inner.nullable };
  }

  const types = Array.isArray(schema.type) ? schema.type : [schema.type ?? 'object'];
  const nullable = types.includes('null');
  const type = types.find(t => t !== 'null') ?? 'null';
  if (type === 'array') {
    const item = describe(schema.items);
    return { type: `${item.type}[]`, ref: item.ref, array: true, nullable };
  }

  return { type: schema.format ? `${type} (${schema.format})` : type, ref: null, array: false, nullable };
}

const used = new Set();
function use(name) {
  if (!name || used.has(name) || !schemas[name]) return;
  used.add(name);
  const schema = schemas[name];
  for (const property of Object.values(schema.properties ?? {})) use(describe(property).ref);
}

const operations = [];
const leftOut = [];
for (const [path, item] of Object.entries(doc.paths ?? {})) {
  for (const [method, op] of Object.entries(item)) {
    if (!op.operationId) continue;
    const entry = { id: op.operationId, method: method.toUpperCase(), path };
    if ((op.tags ?? []).some(t => leftOutTags.has(t)) || leftOutOperations.has(op.operationId)) {
      leftOut.push(entry);
      continue;
    }

    // version 2's operations, a shop's key's own contract, in a group of their own
    entry.group = path.startsWith('/v2/') ? 'Version 2' : path.includes('/customers') ? 'Customers' : 'Payments';
    entry.params = (op.parameters ?? []).map(p => {
      const d = describe(p.schema);
      return {
        name: p.name, in: p.in, type: d.type, ref: d.ref, required: p.required === true,
        default: p.schema?.default === undefined ? null : String(p.schema.default)
      };
    });
    for (const p of entry.params) use(p.ref);

    const body = op.requestBody?.content?.['application/json']?.schema;
    entry.body = body ? { ...describe(body), required: op.requestBody.required === true } : null;
    use(entry.body?.ref);

    entry.responses = Object.entries(op.responses ?? {}).map(([status, response]) => {
      const d = describe(response.content?.['application/json']?.schema);
      use(d.ref);
      return { status, type: response.content ? d.type : null, ref: response.content ? d.ref : null };
    });
    operations.push(entry);
  }
}

const rank = id => (order.indexOf(id) + 1) || order.length + 1;
operations.sort((a, b) => rank(a.id) - rank(b.id));

const types = [...used].sort((a, b) => a.localeCompare(b)).map(name => {
  const schema = schemas[name];
  if (schema.enum) return { name, kind: 'enum', values: schema.enum.map(String), fields: [] };
  const required = new Set(schema.required ?? []);
  return {
    name, kind: 'object', values: [],
    fields: Object.entries(schema.properties ?? {}).map(([field, property]) => {
      const d = describe(property);
      return { name: field, type: d.type, ref: d.ref, nullable: d.nullable, required: required.has(field) };
    })
  };
});

mkdirSync(dirname(target), { recursive: true });
writeFileSync(target, JSON.stringify({
  title: doc.info?.title ?? '',
  version: doc.info?.version ?? '',
  openapi: doc.openapi ?? '',
  groups: ['Payments', 'Customers', 'Version 2'].map(name => ({ name, operations: operations.filter(o => o.group === name) })),
  left_out: leftOut,
  types
}, null, 2) + '\n');

console.log(`${operations.length} operations, ${types.length} types, ${leftOut.length} left out -> ${target}`);

// What the notes lack, or still have for an operation that is gone: read without a YAML parser, by the ids it keys.
if (existsSync(notesFile)) {
  const notes = readFileSync(notesFile, 'utf8');
  const has = key => new RegExp(`^\\s*${key}:`, 'm').test(notes);
  for (const o of operations) if (!has(o.id)) console.log(`no note: operation ${o.id}`);
  for (const o of leftOut) if (!has(o.id)) console.log(`no note: left-out operation ${o.id}`);
  for (const t of types) if (!has(t.name)) console.log(`no note: type ${t.name}`);
  const known = new Set([...operations, ...leftOut].map(o => o.id));
  for (const [, id] of notes.matchAll(/^ {2}((?:Payments|Customers|External|Authentication)_\w+):/gm))
    if (!known.has(id)) console.log(`note of an operation no longer in the document: ${id}`);
}
