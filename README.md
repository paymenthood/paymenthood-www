## About PaymentHood

[PaymentHood](https://www.paymenthood.com) is a payment orchestration platform that
connects your store to 40+ payment providers through a single free, open-source
plugin — with automatic routing, failover, webhook verification and server-side
confirmation handled for you.

- 🔌 **One integration, 40+ providers** — PayPal, Stripe, Adyen, Paystack, Razorpay, Binance Pay and more
- 🆓 **Free & open-source** — no per-transaction fee; you pay only your provider's processing fees
- 🔁 **Automatic routing & failover** — add or switch providers from a dashboard, no code changes
- 🧾 **Recurring / subscription billing** supported on WHMCS
- 🛡️ **Signed webhooks + server-side verification** built in

**Links:** [Website](https://www.paymenthood.com) · [Developers](https://www.paymenthood.com/developer/) · [Integrations](https://www.paymenthood.com/integrations/) · [Create a free account](https://console.paymenthood.com/auth/signup)

## The developer pages

`/developer/` is the documentation of the merchant API, in English only. Its reference, `/developer/api/`, is made from
the API's OpenAPI document, which PaymentHood's build writes to
`src/PaymentHood.Merchant.Client/PaymentHood.Merchant.Api.json`. After every release of the merchant API:

1. `node scripts/developer-api.mjs` (or `node scripts/developer-api.mjs <path to PaymentHood.Merchant.Api.json>` when the
   PaymentHood repository is not beside this one) writes `_data/developer/merchant_api.json` from the released document.
   `/developer/api/` lists every endpoint; each resource has its own page, `/developer/api/<version>/<resource>/`, made
   by `_plugins/developer-api-pages.rb` from `_data/developer/api_pages.yml`. An operation of a controller that file
   does not name stops the build: give the new controller a page there.
2. The reference's words are the API's own doc comments, which the document carries and Scalar and the client show
   too: what an operation does (its `<summary>` its title, its `<remarks>` the rest), each parameter's `<param>`, and
   each type's and field's `<summary>`, in PaymentHood's `src/PaymentHood.Merchant.Api/Controllers/V2` and
   `src/PaymentHood.Services/Dtos/V2`. The script names every operation, parameter, type and field without words: write
   them there, from the code, never here. A link in them is whole (`https://www.paymenthood.com/developer/...`), and
   one to `https://www.paymenthood.com/developer/api/#op-<id>` or `#type-<name>` reaches the page that shows it.
3. Read the guides (quick start, payments, webhook signing) against what changed. The verification samples are in
   `_includes/developer/samples/`, shown as they are; prove a changed one against a signature PaymentHood makes before it
   is published.
