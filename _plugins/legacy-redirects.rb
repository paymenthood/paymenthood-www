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
    "/blog/best-free-payment-gateway-plugins-woocommerce/" => "/integrations/woocommerce/",  # integrations/woocommerce/index.html
    "/blog/how-payment-orchestration-works/" => "/payment-orchestration/",  # payment-orchestration/index.html
    "/blog/how-to-improve-your-payment-approval-rate/" => "/payment-infrastructure/global-payments/",  # payment-infrastructure/global-payments/index.html
    "/blog/payment-gateway-downtime-failover/" => "/payment-infrastructure/failover/",  # payment-infrastructure/failover/index.html
    "/blog/payment-provider-not-supported/" => "/providers/",  # providers/index.html
    "/blog/risks-of-letting-ai-agents-pay/" => "/blog/automated-retries-payment-idempotency/",  # _posts/2026-09-05-automated-retries-payment-idempotency.md
    "/blog/single-payment-processor-limitations/" => "/payment-infrastructure/orchestration-vs-single-gateway/",  # payment-infrastructure/orchestration-vs-single-gateway/index.html
    "/blog/vibe-coding-payments-adding-a-second-provider/" => "/integrations/ai-builders/",  # integrations/ai-builders/index.html
    "/blog/webhooks-for-payment-events/" => "/blog/webhook-verification-reconciliation/",  # _posts/2026-09-05-webhook-verification-reconciliation.md
    "/blog/woocommerce-multiple-payment-gateways-one-plugin/" => "/integrations/woocommerce/",  # integrations/woocommerce/index.html
    "/contact-us.html" => "/contact-us/",  # contact-us.html
    "/features.html" => "/",  # index.html
    "/integrations/j2commerce/amazon-pay/" => "/integrations/j2commerce/amazon-payment-services/",  # integrations/j2commerce/amazon-payment-services/index.html
    "/integrations/phoca-cart/amazon-pay/" => "/integrations/phoca-cart/amazon-payment-services/",  # integrations/phoca-cart/amazon-payment-services/index.html
    "/integrations/virtuemart/amazon-pay/" => "/integrations/virtuemart/amazon-payment-services/",  # integrations/virtuemart/amazon-payment-services/index.html
    "/integrations/whmcs/amazon-pay/" => "/integrations/whmcs/amazon-payment-services/",  # integrations/whmcs/amazon-payment-services/index.html
    "/integrations/woocommerce/amazon-pay/" => "/integrations/woocommerce/amazon-payment-services/",  # integrations/woocommerce/amazon-payment-services/index.html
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
    "/trust-center/shared-responsibility.html" => "/trust-center/shared-responsibility/",  # trust-center/shared-responsibility.html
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
  # or a blog post, which was never translated. A URL retired from a translated page is not listed here.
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
