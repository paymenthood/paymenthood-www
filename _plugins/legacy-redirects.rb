# Redirect pages for retired site URLs, VpnHood.www's plugin.
#
# GitHub Pages cannot answer with a 301, so a retired URL gets a stub: canonical, noindex, a
# script that keeps the #fragment, and a meta refresh for a browser without JavaScript; never in
# the sitemap. A Cloudflare redirect rule on www.paymenthood.com, when one is configured, 301s at
# the edge first and these stubs are never served; they are what covers the site when it is not.
#
# The wrinkle a single stub would miss: every page carrying `i18n:` front matter is cloned into
# each /<lang>/ tree by _plugins/i18n-pages.rb, so retiring one page retires a URL per language.
# Each entry therefore emits a stub per language too, pointing at that language's copy of the
# destination, unless its old address only ever existed in English (ENGLISH_ONLY). Runs at :low so
# the clones exist already and a real page is never overwritten.
#
# This is the only redirect mechanism: no `redirect_from:` front matter (jekyll-redirect-from is
# gone), no Cloudflare rule without its entry here.
module PhLegacyRedirects
  REDIRECTS = {
    "/blog/" => "/docs/",  # docs/index.html
    "/blog/automated-retries-payment-idempotency/" => "/developer/payments/#create",  # developer/payments/index.html
    "/blog/best-free-payment-gateway-plugins-woocommerce/" => "/integrations/woocommerce/",  # integrations/woocommerce/index.html
    "/blog/card-testing-fraud-signup-forms/" => "/docs/stop-card-testing/",  # docs/stop-card-testing/index.html
    "/blog/chargebacks-across-multiple-payment-providers/" => "/docs/disputes/",  # docs/disputes/index.html
    "/blog/do-you-need-pci-compliance-to-accept-payments/" => "/docs/pci-compliance/",  # docs/pci-compliance/index.html
    "/blog/how-payment-orchestration-works/" => "/payment-orchestration/",  # payment-orchestration/index.html
    "/blog/how-to-accept-crypto-payments/" => "/docs/accept-crypto/",  # docs/accept-crypto/index.html
    "/blog/how-to-add-a-payment-gateway-to-virtuemart/" => "/integrations/virtuemart/installation/",  # integrations/virtuemart/installation/index.html
    "/blog/how-to-add-a-payment-gateway-to-whmcs/" => "/integrations/whmcs/installation/",  # integrations/whmcs/installation/index.html
    "/blog/how-to-add-a-payment-gateway-to-woocommerce/" => "/integrations/woocommerce/installation/",  # integrations/woocommerce/installation/index.html
    "/blog/how-to-improve-your-payment-approval-rate/" => "/payment-infrastructure/global-payments/",  # payment-infrastructure/global-payments/index.html
    "/blog/local-payment-methods-why-cards-lose-sales/" => "/payment-infrastructure/global-payments/",  # payment-infrastructure/global-payments/index.html
    "/blog/payment-account-hold-rolling-reserve/" => "/docs/payouts-on-hold/",  # docs/payouts-on-hold/index.html
    "/blog/payment-gateway-downtime-failover/" => "/payment-orchestration/",  # payment-orchestration/index.html
    "/blog/payment-integration/" => "/docs/pci-compliance/",  # docs/pci-compliance/index.html
    "/blog/payment-method-not-available-for-your-currency/" => "/docs/not-at-checkout/",  # docs/not-at-checkout/index.html
    "/blog/payment-provider-not-supported/" => "/providers/",  # providers/index.html
    "/blog/payment-reconciliation-across-multiple-providers/" => "/docs/match-payouts/",  # docs/match-payouts/index.html
    "/blog/payment-successful-order-still-pending/" => "/docs/order-still-pending/",  # docs/order-still-pending/index.html
    "/blog/refunds-across-multiple-payment-providers/" => "/docs/refunds/",  # docs/refunds/index.html
    "/blog/risks-of-letting-ai-agents-pay/" => "/developer/payments/#create",  # developer/payments/index.html
    "/blog/single-payment-processor-limitations/" => "/payment-infrastructure/orchestration-vs-single-gateway/",  # payment-infrastructure/orchestration-vs-single-gateway/index.html
    "/blog/statement-descriptor-mismatch-disputes/" => "/docs/disputes/",  # docs/disputes/index.html
    "/blog/subscription-dunning-recovering-failed-renewals/" => "/docs/whmcs-renewals/",  # docs/whmcs-renewals/index.html
    "/blog/switch-payment-providers-without-losing-sales/" => "/docs/switch-providers/",  # docs/switch-providers/index.html
    "/blog/test-your-checkout-before-you-go-live/" => "/docs/test-your-checkout/",  # docs/test-your-checkout/index.html
    "/blog/vibe-coding-payments-adding-a-second-provider/" => "/integrations/ai-builders/",  # integrations/ai-builders/index.html
    "/blog/webhook-verification-reconciliation/" => "/developer/webhooks/signing/",  # developer/webhooks/signing/index.html
    "/blog/webhooks-for-payment-events/" => "/developer/webhooks/signing/",  # developer/webhooks/signing/index.html
    "/blog/what-is-payment-orchestration/" => "/payment-orchestration/",  # payment-orchestration/index.html
    "/blog/why-customers-abandon-checkout-at-the-redirect/" => "/docs/payers-leave-checkout/",  # docs/payers-leave-checkout/index.html
    "/blog/why-payments-fail/" => "/docs/payment-declined/",  # docs/payment-declined/index.html
    "/blog/why-whmcs-recurring-payments-fail/" => "/docs/whmcs-renewals/",  # docs/whmcs-renewals/index.html
    "/blog/woocommerce-multiple-payment-gateways-one-plugin/" => "/integrations/woocommerce/",  # integrations/woocommerce/index.html
    "/contact-us.html" => "/contact-us/",  # contact-us.html
    "/developer/api/v2/app/" => "/developer/api/v1/app/",  # the merchant API's version 1 (_plugins/developer-api-pages.rb)
    "/developer/api/v2/checkout-sessions/" => "/developer/api/v1/checkout-sessions/",  # _plugins/developer-api-pages.rb
    "/developer/api/v2/customers/" => "/developer/api/v1/customers/",  # _plugins/developer-api-pages.rb
    "/developer/api/v2/payment-profiles/" => "/developer/api/v1/gateways/",  # _plugins/developer-api-pages.rb
    "/developer/api/v2/payments/" => "/developer/api/v1/payments/",  # _plugins/developer-api-pages.rb
    "/developer/api/v2/refunds/" => "/developer/api/v1/refunds/",  # _plugins/developer-api-pages.rb
    "/developer/v2/" => "/developer/v1/",  # developer/v1/index.html
    "/features.html" => "/",  # index.html
    "/integrations/j2commerce/amazon-pay/" => "/providers/amazon-payment-services/",  # providers/amazon-payment-services/index.html
    "/integrations/phoca-cart/amazon-pay/" => "/providers/amazon-payment-services/",  # providers/amazon-payment-services/index.html
    "/integrations/virtuemart/amazon-pay/" => "/providers/amazon-payment-services/",  # providers/amazon-payment-services/index.html
    "/integrations/whmcs/amazon-pay/" => "/providers/amazon-payment-services/",  # providers/amazon-payment-services/index.html
    "/integrations/woocommerce/amazon-pay/" => "/providers/amazon-payment-services/",  # providers/amazon-payment-services/index.html
    "/j2commerce/" => "/integrations/j2commerce/",  # integrations/j2commerce/index.html
    "/j2commerce/installation/" => "/integrations/j2commerce/installation/",  # integrations/j2commerce/installation/index.html
    "/phoca-cart/" => "/integrations/phoca-cart/",  # integrations/phoca-cart/index.html
    "/phoca-cart/installation/" => "/integrations/phoca-cart/installation/",  # integrations/phoca-cart/installation/index.html
    "/plugins.html" => "/integrations/",  # integrations/index.html
    "/plugins/" => "/integrations/",  # integrations/index.html
    "/pricing.html" => "/pricing/",  # pricing.html
    "/privacy-policy.html" => "/legal/privacy-policy/",  # legal/privacy-policy/index.html
    "/privacy-policy/" => "/legal/privacy-policy/",  # legal/privacy-policy/index.html
    "/privacy.html" => "/legal/privacy-policy/",  # legal/privacy-policy/index.html
    "/privacy/" => "/legal/privacy-policy/",  # legal/privacy-policy/index.html
    "/providers.html" => "/providers/",  # providers.html
    "/providers/amazon-pay/" => "/providers/amazon-payment-services/",  # providers/amazon-payment-services/index.html
    "/security/" => "/trust-center/",  # trust-center/index.html
    "/term-of-use.html" => "/legal/terms-of-use/",  # legal/terms-of-use/index.html
    "/term-of-use/" => "/legal/terms-of-use/",  # legal/terms-of-use/index.html
    "/terms.html" => "/legal/terms-of-use/",  # legal/terms-of-use/index.html
    "/terms/" => "/legal/terms-of-use/",  # legal/terms-of-use/index.html
    "/thank-you.html" => "/thank-you/",  # thank-you.html
    "/trust-center/shared-responsibility.html" => "/trust-center/",  # trust-center/index.html
    "/virtuemart/" => "/integrations/virtuemart/",  # integrations/virtuemart/index.html
    "/virtuemart/installation/" => "/integrations/virtuemart/installation/",  # integrations/virtuemart/installation/index.html
    "/whmcs-plugin.html" => "/integrations/whmcs/",  # integrations/whmcs/index.html
    "/whmcs/" => "/integrations/whmcs/",  # integrations/whmcs/index.html
    "/whmcs/installation/" => "/integrations/whmcs/installation/",  # integrations/whmcs/installation/index.html
    "/woocommerce-plugin.html" => "/integrations/woocommerce/",  # integrations/woocommerce/index.html
    "/woocommerce/" => "/integrations/woocommerce/",  # integrations/woocommerce/index.html
    "/woocommerce/installation/" => "/integrations/woocommerce/installation/",  # integrations/woocommerce/installation/index.html
  }.freeze
  # Every address above existed in English only: retired before the site had a second language,
  # a blog post, which was never translated, or a developer page, which is English only (the
  # merchant API's version 2 guide and reference pages, replaced by version 1's on 2026-12-11). A
  # URL retired from a translated page is not listed here.
  ENGLISH_ONLY = REDIRECTS.keys.freeze

  class Generator < Jekyll::Generator
    safe false
    priority :low

    def generate(site)
      languages = (site.data["i18n"] || {}).keys - ["en"]
      taken = site.pages.map(&:url).to_set
      REDIRECTS.each do |from, to|
        emit(site, taken, from, to, "en")
        next if ENGLISH_ONLY.include?(from)
        languages.each { |lang| emit(site, taken, "/#{lang}#{from}", "/#{lang}#{to}", lang) }
      end

      # The /integrations/<platform>/<provider>/ pages, retired on 2026-11-30: every pair a
      # provider's `platforms` names, in every language, lands on the provider's own page, which
      # names the platforms it works on and links each one's install guide.
      (site.data["providers"] || {}).each_value do |prov|
        (prov["platforms"] || []).each do |plat|
          from = "/integrations/#{plat}/#{prov["slug"]}/"
          to = "/providers/#{prov["slug"]}/"
          emit(site, taken, from, to, "en")
          languages.each { |lang| emit(site, taken, "/#{lang}#{from}", "/#{lang}#{to}", lang) }
        end
      end

      # The Moniepoint page, folded into Monnify's on 2026-12-08 (Monnify is Moniepoint's gateway, and one adapter of
      # PaymentHood's serves both): its page and its retired platform pages, in every language, land on Monnify's.
      ["/providers/moniepoint/", *%w[woocommerce whmcs virtuemart phoca-cart j2commerce].map { |plat| "/integrations/#{plat}/moniepoint/" }].each do |from|
        emit(site, taken, from, "/providers/monnify/", "en")
        languages.each { |lang| emit(site, taken, "/#{lang}#{from}", "/#{lang}/providers/monnify/", lang) }
      end

      # The Sub-processors page, removed on 2026-12-01 (the Terms of Use name the kinds of providers and an
      # account's owner may ask which they are, as VpnHood.www's): every language lands on its Security page.
      emit(site, taken, "/sub-processors/", "/trust-center/", "en")
      languages.each { |lang| emit(site, taken, "/#{lang}/sub-processors/", "/#{lang}/trust-center/", lang) }

      # The shared-responsibility page, removed on 2026-12-06 with the Security page's rewrite as a marketing page (its
      # public list of what PaymentHood lacks went with it; a vendor's review is answered privately): every language
      # lands on its Security page.
      emit(site, taken, "/trust-center/shared-responsibility/", "/trust-center/", "en")
      languages.each do |lang|
        emit(site, taken, "/#{lang}/trust-center/shared-responsibility/", "/#{lang}/trust-center/", lang)
      end

      # The payment failover page, removed on 2026-12-01 with every claim of automatic failover, which PaymentHood
      # does not do: every language lands on its payment orchestration page, which says what happens when a provider is
      # down (the payment infrastructure guide it went to first was folded into that page on 2026-12-08).
      emit(site, taken, "/payment-infrastructure/failover/", "/payment-orchestration/", "en")
      languages.each do |lang|
        emit(site, taken, "/#{lang}/payment-infrastructure/failover/", "/#{lang}/payment-orchestration/", lang)
      end

      # The payment infrastructure hub, folded into the payment orchestration page on 2026-12-08 (its billing-versus-payments
      # section and its Stripe Billing question went there; the rest repeated it or described jobs PaymentHood does not
      # do): every language lands on its orchestration page. The three pages under its address keep theirs.
      emit(site, taken, "/payment-infrastructure/", "/payment-orchestration/", "en")
      languages.each do |lang|
        emit(site, taken, "/#{lang}/payment-infrastructure/", "/#{lang}/payment-orchestration/", lang)
      end
    end

    private

    def emit(site, taken, from, to, lang)
      if taken.include?(from)
        Jekyll.logger.warn "Legacy redirects:", "#{from} is a real page - skipping the redirect"
        return
      end
      site.pages << RedirectPage.new(site, from, to, lang)
      taken << from
    end
  end

  class RedirectPage < Jekyll::PageWithoutAFile
    def initialize(site, url, target, lang = "en")
      super(site, site.source, "", "index.html")
      data["permalink"] = url
      data["sitemap"] = false # jekyll-sitemap must not advertise a redirect stub
      data["layout"] = nil
      # The script keeps the #fragment (a meta refresh drops it); the refresh covers no-JS.
      self.content = <<~HTML
        <!doctype html>
        <html lang="#{lang}">
          <head>
            <meta charset="utf-8" />
            <title>Redirecting&hellip;</title>
            <link rel="canonical" href="#{absolute(site, target)}" />
            <meta name="robots" content="noindex" />
            <script>location.replace(#{target.to_json} + location.hash)</script>
            <meta http-equiv="refresh" content="0; url=#{target}" />
          </head>
          <body>
            <h1>Redirecting&hellip;</h1>
            <p><a href="#{target}">Continue to the new location</a></p>
          </body>
        </html>
      HTML
    end

    private

    def absolute(site, target)
      return target if target.start_with?("http://", "https://")
      "#{site.config["url"]}#{target}"
    end
  end
end
