*Effective: 2026-12-01.*

**In short:** PaymentHood is software that connects your business to the payment providers you choose. We never hold your money: your providers pay you directly, under your own agreements with them. The service is provided as it is, without guarantees, and our liability is limited as these terms set out. You are responsible for your business, your customers and your use of the service. These short lines are not a substitute for the terms below.

## 1. Who we are and what these terms cover

PaymentHood is owned and operated by **OmegaHood LLC** ("OmegaHood", "we", "us", "our"). These Terms of Use ("Terms") are an agreement between OmegaHood LLC and the business that uses PaymentHood ("you", the "Merchant").

They cover the PaymentHood service: the console, the checkout pages, the APIs, the webhooks, the PaymentHood ID account you sign in with, our plugins and integrations, our documentation, and the website www.paymenthood.com (together, the "Service").

You accept these Terms when you create an account, connect a plugin, call our APIs or otherwise use the Service. If you use the Service on behalf of a company or other organisation, you confirm that you are authorised to accept these Terms for it, and "you" means that organisation. The Service is for businesses: you must be at least 18 years old and use it for your trade, business or profession, not as a consumer.

## 2. Words we use

- **Customer:** a person who pays you through the Service.
- **Payment provider:** a payment service provider, such as Stripe or PayPal, that you connect to PaymentHood to process your payments.
- **License:** the pair of apps we make for you, a live app for real payments and a sandbox app for tests, which you connect your store or plugin to. You may hold more than one.
- **Premium:** the paid option of a license, which lets you brand the checkout as your own.
- **Your data:** the information you and your customers put into the Service, including your settings, your payment provider credentials and your payment records.

## 3. What PaymentHood is, and what it is not

PaymentHood is payment orchestration software. It creates payments at the payment providers you connect, shows your customers a checkout page, routes each payment according to your settings, applies the fraud rules you configure, keeps a record of each payment and tells your systems what happened.

PaymentHood is **not** a bank, a payment processor, an acquirer, a money transmitter or a payment facilitator, and we are not a party to your sales. In particular:

- **We never receive, hold or transfer your funds.** Each payment is settled by your payment provider directly to you, under your agreement with that provider.
- **We do not collect card numbers.** Card details are entered on your payment provider's own pages or fields and go directly to that provider. We work only with the references and tokens the provider returns.
- **We do not decide whether a payment succeeds.** Your payment provider and the card networks approve or decline it; our part is to carry out your settings, including your fraud rules.

## 4. Your account and its security

You sign in to the console with a PaymentHood ID account, by email or with Google or Apple. You must give us accurate information and keep it current.

You are responsible for everything done through your account, by the people you invite to your team, and with your API keys and webhook signing secrets. Keep them secret, give each person and each system only the access it needs, and replace a key or secret at once if you think someone else has it. Tell us without delay at support@paymenthood.com if you learn of any unauthorised use.

## 5. Your payment providers

To accept real payments you need your own account with each payment provider you connect, and you must comply with that provider's terms, rules and restrictions, including its lists of businesses it does not serve. Your relationship with each provider is directly between you and that provider. You alone are responsible for its fees, refunds, chargebacks, disputes, reserves and any other obligations under that agreement.

When you connect a payment provider, you authorise us to use the credentials or connection you give us to act for you at that provider: to create, capture, cancel and refund payments, to read their status, disputes and settlement information, and to receive the provider's notifications. We store payment provider credentials encrypted and use them only to run the Service for you.

Payment providers are independent of us. We are not responsible for their availability, their decisions, the money they hold or release, or changes to their services that affect how PaymentHood can work with them. We may stop supporting a payment provider, for example when it changes or ends its service, and will tell you in advance when we reasonably can.

## 6. Your business and your customers

You are the seller in every sale you make through the Service. You are responsible for your products and services, your prices and taxes, receipts and invoices, delivery, refunds, customer support, and compliance with the laws that apply to your business, including consumer protection, anti-money-laundering, sanctions and data protection laws.

You must tell your customers, in your own privacy notice, how their information is used, and have a lawful basis for sending it to us and to your payment providers. You must not send card numbers or other card security data to our APIs. You remain responsible for the security of your own systems, your website and your store.

Our webhooks tell your systems that something has changed. Before you deliver goods or services, confirm the payment's state from our API or your console, as our [developer documentation](/developer/) describes.

## 7. Data

Our [Privacy Policy](/legal/privacy-policy/) explains how we handle personal information.

**Your customers' personal information.** When the Service processes personal information about your customers, we do so on your behalf and on your instructions, which are your use and configuration of the Service, and only to provide the Service to you. You are the controller of that information and we are your processor. We use the companies listed on our [Sub-processors](/sub-processors/) page, and we give notice before that list changes, as that page describes.

**Your data stays yours.** You give us the right to host, copy, process and transmit your data only as needed to provide, secure and support the Service, to keep records the law requires, and to prevent fraud and abuse. We may use statistics drawn from the Service that identify neither you nor any person to operate and improve it.

**When you leave.** You can read your payment records through the console and the APIs, and keep your own copy, while your account is open. After your account is closed we delete or anonymise your data within a reasonable period, except records we must keep for legal, tax, fraud-prevention or dispute purposes.

## 8. The sandbox

Each license includes a sandbox app for tests. It runs no real payments and moves no money, its records may be cleared, and it must not be used for real transactions or real customers' data.

## 9. Plans, prices and payment

The free plan includes every payment feature. We charge no fee per transaction on any plan; your payment providers charge their own fees, which you pay to them directly.

Premium is billed for each license that has it, monthly and in advance, at the price shown on our [pricing page](/pricing/) when you subscribe, plus any taxes that apply. It renews each month until you cancel it. You can cancel Premium at any time, and that license then returns to the free plan. Fees already paid are not refunded, except where the law requires it. If a payment for Premium fails, we may return that license to the free plan.

We may change our prices. A change to the price of a subscription you already pay for takes effect from your next billing period that begins at least 30 days after we tell you about it.

## 10. Acceptable use

You must not use the Service:

- for anything unlawful, fraudulent or deceptive, or to sell anything your payment providers or the law forbid;
- to test stolen or unauthorised payment cards, or to help anyone else do so;
- in breach of the export control or sanctions laws of the United States or of any other country that apply to you or to us. You confirm that you are not a person or organisation with whom United States law prohibits us from doing business;
- to send malicious code, or to interfere with, overload or disrupt the Service or the systems of anyone connected to it;
- to get around its security, its access controls or its limits, or to reach accounts and data that are not yours;
- to copy, resell or offer it to others as a service of your own, other than through your own stores, without our written agreement; or
- to reverse engineer it, except to the extent the law allows despite this restriction.

The APIs have rate limits and fair-use controls. If your use puts the Service or other merchants at risk, we may limit it. Security research is welcome on the terms of our [vulnerability disclosure policy](/disclosure/).

## 11. Plugins, code samples and documentation

Our plugins and other downloadable code are provided under the license that comes with each of them, which governs that code; for example, the WooCommerce plugin is open source under the GNU General Public License. These Terms govern the Service those plugins connect to. You may use and adapt the code samples in our documentation in your own integration with the Service.

## 12. Ownership

We and our licensors own the Service, including its software, design, documentation and the PaymentHood name and marks. These Terms give you a right to use the Service while they are in force; they do not transfer any ownership to you.

If you use Premium, you give us the right to show your name, logo and other branding on your checkout pages. If you send us feedback or suggestions, we may use them freely, without any obligation to you.

## 13. Changes to the Service

The Service changes as we improve it: we may add, change or remove features. When a change will materially reduce what you rely on, such as removing an API or a feature you use, we will tell you in advance when we reasonably can, through the console, by email or in our documentation.

## 14. Suspension and termination

You may stop using the Service at any time, and you may ask us to close your account by writing to support@paymenthood.com.

We may suspend or end your access, wholly or in part, if you breach these Terms; if your use is unlawful, fraudulent or harmful to us, your customers, other merchants or payment providers; if a payment provider, a court or an authority requires it; or if you do not pay for Premium. Where we reasonably can, we will tell you beforehand and give you a chance to put things right.

When these Terms end, your right to use the Service ends. Sections 5, 6, 7, 9 (for amounts due), 12, 15, 16, 17, 18 and 20 continue to apply.

## 15. No warranties

THE SERVICE IS PROVIDED "AS IS" AND "AS AVAILABLE", WITHOUT WARRANTIES OF ANY KIND, WHETHER EXPRESS, IMPLIED OR STATUTORY, INCLUDING ANY WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, TITLE OR NON-INFRINGEMENT. WE DO NOT WARRANT THAT THE SERVICE WILL BE UNINTERRUPTED, TIMELY, SECURE OR ERROR-FREE, THAT ANY PAYMENT WILL BE APPROVED OR COMPLETED, THAT ANY PAYMENT PROVIDER WILL BE AVAILABLE, OR THAT FRAUD RULES WILL STOP EVERY FRAUDULENT PAYMENT. SOME JURISDICTIONS DO NOT ALLOW THE EXCLUSION OF CERTAIN WARRANTIES, SO SOME OF THESE EXCLUSIONS MAY NOT APPLY TO YOU.

## 16. Limitation of liability

TO THE FULLEST EXTENT THE LAW ALLOWS:

- NEITHER OMEGAHOOD LLC NOR ITS MEMBERS, MANAGERS, EMPLOYEES, CONTRACTORS, AFFILIATES, SUPPLIERS OR LICENSORS WILL BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, EXEMPLARY OR PUNITIVE DAMAGES, OR FOR ANY LOSS OF PROFITS, REVENUE, SALES, BUSINESS, GOODWILL OR DATA, OR FOR CHARGEBACKS, FINES OR FEES IMPOSED BY PAYMENT PROVIDERS OR CARD NETWORKS, ARISING OUT OF OR RELATED TO THE SERVICE OR THESE TERMS, EVEN IF WE WERE TOLD THEY WERE POSSIBLE; AND
- OUR TOTAL LIABILITY FOR ALL CLAIMS ARISING OUT OF OR RELATED TO THE SERVICE OR THESE TERMS WILL NOT EXCEED THE GREATER OF (A) THE AMOUNTS YOU PAID US FOR THE SERVICE IN THE 12 MONTHS BEFORE THE EVENT THAT GAVE RISE TO THE CLAIM, AND (B) ONE HUNDRED US DOLLARS (US$100).

These limits apply whatever the legal basis of the claim, whether contract, tort (including negligence) or otherwise. They do not limit liability that the law does not allow to be limited.

## 17. Your responsibility to us

You will defend, indemnify and hold harmless OmegaHood LLC and its members, managers, employees, contractors and affiliates against any claim, loss, damage, fine or cost, including reasonable lawyers' fees, brought by a third party (including a customer, a payment provider or an authority) that arises out of your business, your products or services, your dealings with your customers or payment providers, your data, your breach of these Terms, or your violation of any law or of anyone's rights.

## 18. Governing law and disputes

These Terms, and any dispute arising out of or related to them or the Service, are governed by the laws of the State of California, United States, without regard to its conflict-of-laws rules. Before starting any proceedings, the party with a complaint will first write to the other, and both will try in good faith to resolve it within 30 days. If they cannot, the state and federal courts located in California have exclusive jurisdiction, and both parties consent to it. Either party may still seek urgent injunctive relief in any competent court.

## 19. Changes to these Terms

We may update these Terms. The current version is always on this page, with its effective date at the top. If a change is material, we will tell you by email or in the console at least 15 days before it takes effect, except where a change is required by law or by a payment provider sooner. If you keep using the Service after a change takes effect, you accept the updated Terms; if you do not agree, stop using the Service and close your account.

## 20. General

- **Entire agreement:** these Terms and the Privacy Policy are the whole agreement between you and us about the Service. If we sign a separate written agreement with you, it prevails where the two differ.
- **Assignment:** you may not transfer these Terms without our written consent. We may transfer them as part of a merger, acquisition or sale of our business or assets.
- **Events beyond control:** neither party is liable for a delay or failure caused by events beyond its reasonable control, such as a failure of a payment provider, a network, a hosting provider or a power supply, a natural disaster, war, or an act of government.
- **No waiver; severability:** if we do not enforce a provision, we do not waive it. If any provision is found unenforceable, it is enforced to the extent possible and the rest of these Terms remain in effect.
- **Relationship:** you and we are independent contractors. These Terms create no partnership, agency, employment or fiduciary relationship.
- **Notices:** we send notices to the email address of your account or show them in the console. You send notices to us at support@paymenthood.com.
- **Language:** these Terms are written in English. If we provide a translation, the English version prevails.

## 21. Contact

OmegaHood LLC, the company behind PaymentHood: support@paymenthood.com.
