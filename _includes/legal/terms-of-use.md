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

Payment providers are independent of us. We are not responsible for their availability, their decisions, the money they hold or release, or changes to their services that affect how PaymentHood can work with them. We may stop supporting a payment provider, for example when it changes or ends its service.

## 6. Your business and your customers

You are the seller in every sale you make through the Service. You are responsible for your products and services, your prices and taxes, receipts and invoices, delivery, refunds, customer support, and compliance with the laws that apply to your business, including consumer protection, anti-money-laundering, sanctions and data protection laws.

You must tell your customers, in your own privacy notice, how their information is used, and have a lawful basis for sending it to us and to your payment providers. You must not send card numbers or other card security data to our APIs. You remain responsible for the security of your own systems, your website and your store.

Our webhooks tell your systems that something has changed. Before you deliver goods or services, confirm the payment's state from our API or your console, as our [developer documentation](/developer/) describes.

## 7. Data

Our [Privacy Policy](/legal/privacy-policy/) explains how we handle personal information.

**Your customers' personal information.** The Service holds personal data of your customers and of your team. For that data you decide why and how it is used, and we process it only on your behalf, to provide the Service. Where data-protection law applies to it, you are the controller and we are your processor, and this section is the agreement between us that the law asks for:

- **Your instructions.** We process that data only as these Terms and your use and configuration of the Service instruct us, and as the law requires of us. We will tell you if we think an instruction breaks the law.
- **What it is.** The data is what your account keeps about your customers and your team, such as their contact details and their payments. It is processed for as long as your account is there, to run it.
- **Confidentiality and security.** Only people who need the data to provide the Service may reach it, and they are bound to keep it confidential. We protect it with measures that fit the risk, such as encrypted connections, encrypted payment provider credentials and keeping each merchant's data apart from every other's.
- **Other processors.** We use the service providers listed on our [Sub-processors](/sub-processors/) page. We hold them to the same duties, and we remain responsible for what they do with the data.
- **Helping you.** We help you, as far as the Service allows, to answer your customers' requests about their data and to meet your own duties under data-protection law.
- **Incidents.** We tell you without undue delay when we learn that the data was lost, changed or disclosed against these Terms.
- **Transfers.** We and our providers may process the data in the United States and other countries. Where the law requires a safeguard for that, the standard contractual clauses approved for it apply between us.
- **Showing that we keep to this.** On your reasonable request we give you the information you need to see that we keep to this section.

**Your data stays yours.** You give us the right to host, copy, process and transmit your data only as needed to provide, secure and support the Service, to keep records the law requires, and to prevent fraud and abuse. We may use statistics drawn from the Service that identify neither you nor any person to operate and improve it.

**When you leave.** You can read your payment records through the console and the APIs, and keep your own copy, while your account is open. When your account ends, we delete its data, or give it back to you first if you ask, unless the law requires us to keep it. Copies in our backups are deleted as the backups run out.

## 8. The sandbox

Each license includes a sandbox app for tests. It runs no real payments and moves no money, its records may be cleared, and it must not be used for real transactions or real customers' data.

## 9. Plans, prices and payment

The free plan includes every payment feature. We charge no fee per transaction on any plan; your payment providers charge their own fees, which you pay to them directly.

Premium is billed for each license that has it, monthly and in advance, at the price shown on our [pricing page](/pricing/), plus any taxes that apply. It renews each month until you cancel it. You can cancel Premium at any time, and that license then returns to the free plan. Fees already paid are not refunded, except where the law requires it. If a payment for Premium fails, we may return that license to the free plan.

We may change our plans, our prices and what each plan includes at any time. A new price applies from your next billing period, not to one you have already paid for.

## 10. Acceptable use

You must not use the Service:

- for anything unlawful, fraudulent or deceptive, or to sell anything your payment providers or the law forbid;
- to test stolen or unauthorised payment cards, or to help anyone else do so;
- to send malicious code, or to interfere with, overload or disrupt the Service or the systems of anyone connected to it;
- to get around its security, its access controls or its limits, or to get into accounts and data that are not yours;
- to copy, resell or offer it to others as a service of your own, other than through your own stores, without our written agreement; or
- to reverse engineer it, except to the extent the law allows despite this restriction.

The APIs limit repeated or excessive requests, to protect the Service and every merchant on it. Security research is welcome on the terms of our [vulnerability disclosure policy](/disclosure/).

**Export and sanctions compliance.** You represent that you are not located in a country or region subject to a comprehensive U.S. Government embargo or designated by the U.S. Government as supporting terrorism, and that you are not on a U.S. Government list of prohibited or restricted parties. You must not use the Service, or sell through it, in violation of U.S. export-control or sanctions laws or the applicable laws of the places where you and your customers are.

## 11. Plugins, code samples and documentation

Our plugins and other downloadable code are provided under the license that comes with each of them, which governs that code; for example, the WooCommerce plugin is open source under the GNU General Public License. These Terms govern the Service those plugins connect to. You may use and adapt the code samples in our documentation in your own integration with the Service.

## 12. Ownership

We and our licensors own the Service, including its software, design, documentation and the PaymentHood name and marks. These Terms give you a right to use the Service while they are in force; they do not transfer any ownership to you.

If you use Premium, you give us the right to show your name, logo and other branding on your checkout pages. If you send us feedback or suggestions, we may use them freely, without any obligation to you.

## 13. Suspension, ending and changes to the Service

We may suspend or end an account, or refuse the Service to anyone, that breaks these Terms or puts other people, other merchants, payment providers or the Service at risk, or when a payment provider, a court or an authority requires it.

You may stop using the Service at any time, and you may ask us to close your account by writing to us.

We may change, suspend or end the Service or any part of it. Where we can, we will tell you in good time before we end it.

## 14. Disclaimer of warranties

The Service is provided "as is" and "as available", without warranties of any kind, whether express or implied, including merchantability, fitness for a particular purpose and non-infringement, to the extent permitted by law. We do not promise that the Service will always be available, uninterrupted or error-free, that any payment will be approved, that any payment provider will be available, or that fraud rules will stop every fraudulent payment.

## 15. Limitation of liability

To the extent permitted by law, OmegaHood LLC and its officers, employees, agents and suppliers are not liable for any indirect, incidental, special, consequential or punitive damages, for any loss of data, profits, revenue or sales, or for chargebacks, fines or fees charged by payment providers or card networks, arising from your use of the Service or your inability to use it. Where our liability cannot be excluded, it is limited to the maximum extent permitted by law.

## 16. Indemnification

You agree to indemnify and hold harmless OmegaHood LLC and its officers, employees and agents from any claim or demand, including reasonable attorneys' fees, made by a third party, your customers and payment providers among them, because of your account, your business, your breach of these Terms of Use, or your violation of any law or of the rights of others.

## 17. Changes to these Terms

We may update these Terms of Use from time to time; the current version is always available on this page, and changes take effect when posted here. Every revision is recorded in our website's public repository: see the [change history of these terms](https://github.com/paymenthood/paymenthood-www/commits/main/_includes/legal/terms-of-use.md).

## 18. General

If any part of these Terms is found unenforceable, the rest stays in effect. Our not enforcing a right is not a waiver of it. These Terms, with the Privacy Policy, are the whole agreement between you and us about the Service; a separate written agreement between you and us stands beside them. These Terms of Use are governed by the laws of the State of California.

## 19. Contact us

- Mailing address: OmegaHood LLC, 8605 Santa Monica Blvd #281050, West Hollywood, CA 90069, USA
- Email: **[support@paymenthood.com](mailto:support@paymenthood.com)**
