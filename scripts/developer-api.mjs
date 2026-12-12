// Writes the merchant API reference's data, _data/developer/merchant_api.json, from PaymentHood's OpenAPI document, so
// /developer/api/ shows the API as released: its operations, their parameters and bodies, every type they use, and their
// words. The words are the API's own doc comments, which the document carries as its summaries and descriptions (Markdown,
// written here as HTML), and which Scalar and the client show too; they are written in PaymentHood's code, never here
// (owner, 2026-12-04: the reference's words in one place).
//
//   node scripts/developer-api.mjs [path to PaymentHood.Merchant.Api.json]
//
// The default path is the PaymentHood repository beside this one. Run it after every release of the merchant API and
// read what it reports: an operation, a parameter, a type or a field without words, which PaymentHood's doc comments lack.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const source = resolve(process.argv[2] ??
  join(root, '..', 'PaymentHood', 'src', 'PaymentHood.Merchant.Client', 'PaymentHood.Merchant.Api.json'));
const target = join(root, '_data', 'developer', 'merchant_api.json');

// The site's own pages, which the doc comments link to whole: here they are the site's paths, and a link to the reference's
// index with an operation or a type (#op-..., #type-...) is that anchor alone, which the resource pages send on to the page
// that shows it (_plugins/developer-api-pages.rb).
const site = 'https://www.paymenthood.com';
const reference = `${site}/developer/api/#`;

// The order a reader looks for them in; an operation added later comes after these, in the document's order.
const order = [
  'App_Get', 'App_RetireKey',
  'Payments_Create', 'Payments_Get', 'Payments_List', 'Payments_Capture', 'Payments_Cancel', 'Payments_ReleaseHold',
  'Payments_Reconcile',
  'CheckoutSessions_Create', 'CheckoutSessions_Get',
  'Refunds_Create', 'Refunds_List', 'Refunds_Get',
  'Customers_Get', 'Customers_Patch',
  'PaymentMethods_List', 'PaymentMethods_Get', 'PaymentMethods_Update', 'PaymentMethods_Delete',
  'Mandates_List', 'Mandates_Revoke',
  'PaymentMethodSessions_Create', 'PaymentMethodSessions_Get',
  'Gateways_List', 'Gateways_ListProviders',
  'Events_Get', 'Events_Set', 'Events_SendTest',
  'Connections_Create'
];

const doc = JSON.parse(readFileSync(source, 'utf8').replace(/^﻿/, ''));
const schemas = doc.components?.schemas ?? {};
const refName = ref => ref.split('/').pop();
const missing = [];

// The document's Markdown as the page's HTML: what doc comments make of <c>, <b>, <i>, <a href> and <para> (code, strong,
// emphasis, links and paragraphs), the rest as text. Paragraphs are lines apart, as a table cell takes them too.
function html(markdown, what) {
  if (!markdown?.trim()) {
    missing.push(what);
    return null;
  }

  const escape = text => text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const href = url => url.startsWith(reference) ? `#${url.slice(reference.length)}`
    : url.startsWith(`${site}/`) ? url.slice(site.length) : url;

  return markdown.trim().split(/\n\s*\n/).map(paragraph => {
    const codes = [];
    let text = paragraph.replace(/\s*\n\s*/g, ' ')
      .replace(/`([^`]+)`/g, (_, code) => `\u0001${codes.push(code) - 1}\u0001`);

    text = escape(text)
      .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, label, url) => `<a href="${href(url)}">${label}</a>`)
      .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
      .replace(/\*([^*]+)\*/g, '<em>$1</em>');

    return text.replace(/\u0001(\d+)\u0001/g, (_, i) => `<code>${escape(codes[Number(i)])}</code>`);
  }).join('<br><br>');
}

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
for (const [path, item] of Object.entries(doc.paths ?? {})) {
  for (const [method, op] of Object.entries(item)) {
    if (!op.operationId) continue;
    const entry = { id: op.operationId, method: method.toUpperCase(), path };

    // each operation in its version's group, by its path's start (/v1/...); and whether it takes a shop's key, as the
    // document's security says (a store's connect and the providers' list take none)
    entry.group = `Version ${path.match(/^\/v(\d+)\//)?.[1] ?? doc.info?.version ?? ''}`;
    entry.key = (op.security ?? doc.security ?? []).length > 0;
    entry.summary = op.summary?.trim() || null;
    if (!entry.summary) missing.push(`operation ${op.operationId}: its summary`);
    entry.description = html(op.description, `operation ${op.operationId}: its description`);
    entry.params = (op.parameters ?? []).map(p => {
      const d = describe(p.schema);
      return {
        name: p.name, in: p.in, type: d.type, ref: d.ref, required: p.required === true,
        default: p.schema?.default === undefined ? null : String(p.schema.default),
        description: html(p.description, `parameter ${p.name} of ${op.operationId}`)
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
  const description = html(schema.description, `type ${name}`);
  if (schema.enum) return { name, kind: 'enum', description, values: schema.enum.map(String), fields: [] };
  const required = new Set(schema.required ?? []);
  return {
    name, kind: 'object', description, values: [],
    fields: Object.entries(schema.properties ?? {}).map(([field, property]) => {
      const d = describe(property);
      return {
        name: field, type: d.type, ref: d.ref, nullable: d.nullable, required: required.has(field),
        description: html(property.description, `field ${field} of ${name}`)
      };
    })
  };
});

mkdirSync(dirname(target), { recursive: true });
writeFileSync(target, JSON.stringify({
  title: doc.info?.title ?? '',
  version: doc.info?.version ?? '',
  openapi: doc.openapi ?? '',
  groups: [...new Set(operations.map(o => o.group))]
    .map(name => ({ name, operations: operations.filter(o => o.group === name) })),
  types
}, null, 2) + '\n');

console.log(`${operations.length} operations, ${types.length} types -> ${target}`);
for (const what of missing) console.log(`no words: ${what}`);
