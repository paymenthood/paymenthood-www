# Puts a data file's copy back into its structure, in the page's language. VpnHood.www keeps the two
# apart: _data/<name>.yml holds structure only (anything under _data/ outside i18n/ is never
# translated), and every word is in _data/i18n/<lang>/<file>.json. PaymentHood's templates read their
# data's fields directly (d.summary, f.q), so this filter gives them the data as before, with each
# copy field taken from the strings of the page's language:
#
#   {% assign d = site.data.providers[slug] | i18n_data: 'provider_stripe' %}
#   {% assign c = site.data.combos['woocommerce-paystack'] | i18n_data: 'integration_woocommerce_combos', 'paystack' %}
#
# A copy key is its field's path, dotted, list items counted from 1: summary, integration.auth,
# methods.2.detail, faqs.3.q, countries.1. A list or map that holds only copy is not in the YAML at
# all; its keys build it. With a prefix, only the keys under "<prefix>." count. A key missing or
# empty in the page's language falls back to English, per key, as the Liquid side does. Every other
# key in the file (a page's own snake_case copy, meta_title) ends up as an unused field.
module PhI18nData
  CACHE = {}

  def self.merged(site, data, file, prefix, lang)
    CACHE[[data.object_id, file, prefix, lang]] ||= begin
      i18n = site.data["i18n"] || {}
      english = (i18n["en"] || {})[file] || {}
      localized = lang == "en" ? english : ((i18n[lang] || {})[file] || {})
      out = deep_copy(data || {})
      english.each do |key, value|
        if prefix
          next unless key.start_with?("#{prefix}.")
          key = key.delete_prefix("#{prefix}.")
        end
        text = localized[prefix ? "#{prefix}.#{key}" : key]
        text = value if text.to_s.empty?
        put(out, key.split("."), text)
      end
      out
    end
  end

  def self.put(node, path, value)
    head, *rest = path
    slot = head.match?(/\A\d+\z/) ? head.to_i - 1 : head
    if rest.empty?
      node[slot] = value
      return
    end
    child = node[slot]
    unless child.is_a?(Hash) || child.is_a?(Array)
      child = rest.first.match?(/\A\d+\z/) ? [] : {}
      node[slot] = child
    end
    put(child, rest, value)
  end

  def self.deep_copy(value)
    case value
    when Hash then value.each_with_object({}) { |(k, v), h| h[k] = deep_copy(v) }
    when Array then value.map { |v| deep_copy(v) }
    else value
    end
  end

  def i18n_data(data, file, prefix = nil)
    page = @context.registers[:page] || {}
    PhI18nData.merged(@context.registers[:site], data, file.to_s, prefix && prefix.to_s, page["lang"] || "en")
  end
end

Liquid::Template.register_filter(PhI18nData)
Jekyll::Hooks.register :site, :pre_render do
  PhI18nData::CACHE.clear
end
