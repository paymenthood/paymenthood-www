// Verifies a webhook from PaymentHood (Standard Webhooks): webhook-signature holds one or more
// "v1,<base64>" entries, each the HMAC-SHA256 of "<webhook-id>.<webhook-timestamp>.<body>" made with
// the shop's signing secret, from the console's Shops page. Node.js, no packages.
const crypto = require('node:crypto');

// how far the webhook's time may be from this server's clock, either way
const TOLERANCE_SECONDS = 5 * 60;

// headers: the request's headers with lowercase names (as Node.js gives them)
// rawBody: the body exactly as it arrived, a Buffer or a string, before any JSON parsing
function verifyPaymentHoodWebhook(secret, headers, rawBody, nowSeconds = Math.floor(Date.now() / 1000)) {
  const id = headers['webhook-id'];
  const timestamp = headers['webhook-timestamp'];
  const signatures = headers['webhook-signature'];
  if (!id || !signatures || !/^[0-9]+$/.test(timestamp || ''))
    return false;

  // an old timestamp is a replay of a webhook someone kept
  if (Math.abs(nowSeconds - Number(timestamp)) > TOLERANCE_SECONDS)
    return false;

  const key = Buffer.from(secret.startsWith('whsec_') ? secret.slice('whsec_'.length) : secret, 'base64');
  const expected = crypto.createHmac('sha256', key)
    .update(`${id}.${timestamp}.`)
    .update(rawBody)
    .digest();

  // one entry per signing secret, separated by spaces: any one that matches is enough
  let valid = false;
  for (const entry of signatures.split(' ')) {
    const [version, value] = entry.split(',');
    if (version !== 'v1' || !value)
      continue;

    const given = Buffer.from(value, 'base64');
    if (given.length === expected.length && crypto.timingSafeEqual(given, expected))
      valid = true;
  }

  return valid;
}

module.exports = { verifyPaymentHoodWebhook };
