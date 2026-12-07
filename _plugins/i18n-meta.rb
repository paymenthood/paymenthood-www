# Gives each page its <title> and meta description from the i18n data files, so page metadata is
# translated by the same per-key pipeline as the copy (one source: _data/i18n/<lang>/<page_key>.json):
#
#   "meta_title":       becomes page.title       (the <title> tag, og:title, the JSON-LD)
#   "meta_description": becomes page.description (the meta description, og:description)
#
# A meta_title never contains the brand: {% seo %} appends " | PaymentHood" itself.
#
# The page names its data file with `i18n: <page_key>` front matter, and its body reads the same
# file through {% assign t = site.data.i18n[ph_lang][page.i18n] %}. Pages without the key (the legal
# pages, blog posts, generated CSS) keep the front matter they declare. A translated key that is
# missing or empty falls back to English, as the Liquid side does.
#
# Runs at :site :pre_render, before any payload is assembled, so jekyll-seo-tag sees the values
# exactly as if they were front matter. The same plugin as VpnHood.www's.
module PhI18nMeta
  def self.apply(site, page)
    key = page.data["i18n"]
    return if key.to_s.empty?

    i18n = site.data["i18n"] || {}
    lang = page.data["lang"] || "en"
    localized = (i18n[lang] || {})[key] || {}
    english = (i18n["en"] || {})[key] || {}

    # An empty string (a skipped translation) falls back like a missing key.
    title = [localized["meta_title"], english["meta_title"]].find { |v| !v.to_s.empty? }
    description = [localized["meta_description"], english["meta_description"]].find { |v| !v.to_s.empty? }
    # The provider claim is one value for the whole site (_config.yml's provider_floor), so a meta
    # line states it as [provider_floor], as the copy does.
    floor = site.config["provider_floor"].to_s
    # In the page's digits, as the copy prints it (_plugins/i18n-format.rb): Persian alone writes its own.
    floor = floor.tr("0123456789%", "۰۱۲۳۴۵۶۷۸۹٪") if lang == "fa"
    title = title.gsub("[provider_floor]", floor) if title
    description = description.gsub("[provider_floor]", floor) if description
    page.data["title"] = title unless title.to_s.empty?
    page.data["description"] = description unless description.to_s.empty?
  end
end

Jekyll::Hooks.register :site, :pre_render do |site|
  documents = site.pages + site.collections.values.flat_map(&:docs)
  documents.each { |page| PhI18nMeta.apply(site, page) }
end
