# Generates the per-language page trees at build time, so no translated page copies live in the
# repo: the translator (vhtranslator) translates only _data/i18n/en/ into sibling folders, and the
# pages are clones whose text all renders from that data through {{ t.* }}, with their title and
# description from _plugins/i18n-meta.rb. The same structure as VpnHood.www's.
#
# Languages are discovered from _data/i18n/<code>/ folders, the rule the language selector uses
# too: committing a translated data folder is all it takes for its whole page tree to exist. Every
# page that declares `i18n:` front matter (and not `translate: false`) is cloned once per language
# and served at /<lang><its URL> through an explicit permalink; the legal pages, the developer pages
# and the asset pages have no `i18n:` key and are never cloned. The clones join site.pages, so hreflang,
# the language selector, jekyll-seo-tag and jekyll-sitemap all see them as ordinary pages. While
# _data/i18n/ holds only en/, nothing is generated.
module PhI18nPages
  class Generator < Jekyll::Generator
    safe false

    def generate(site)
      languages = (site.data["i18n"] || {}).keys - ["en"]
      return if languages.empty?

      sources = site.pages.select { |p| p.data["i18n"] && p.data["translate"] != false }
      languages.each do |lang|
        sources.each { |page| site.pages << clone(site, page, lang) }
      end
      # Every source page and each of its clones knows the languages it exists in, so hreflang and
      # the language selector read a list of twelve instead of scanning every page of the site on
      # every page (4,000 pages in 13 trees took a build past ten minutes).
      sources.each { |page| page.data["ph_langs"] = languages }
      site.pages.each { |page| page.data["ph_langs"] = languages if page.data["lang"] && page.data["i18n"] }
    end

    private

    # A real Jekyll::Page read again from the source file, never `page.dup`: a dup shares renderer
    # state with its source and silently renders the source page's (English) Liquid context into
    # the clone's destination.
    def clone(site, page, lang)
      # A root page's dirname is ".": its clone's path would be ./index.html, which a `defaults`
      # scope in _config.yml written for index.html does not match.
      dir = File.dirname(page.relative_path)
      dir = "" if dir == "."
      copy = Jekyll::Page.new(site, site.source, dir, page.name)
      copy.data["lang"] = lang
      copy.data["permalink"] = "/#{lang}#{page.url}"
      # The territory-qualified Open Graph locale (fa_IR, zh_CN, ...) from _data/languages.yml.
      # jekyll-seo-tag resolves og:locale as page.locale || site.locale || page.lang, so stamping it
      # here makes seo-tag emit the qualified form itself. Meta tag only: URLs, <html lang> and
      # hreflang keep the bare code. Set on every clone, as site.locale exists and an unstamped clone
      # would claim the English en_US; an unmapped language falls back to its bare code.
      lang_meta = site.data["languages"][lang] if site.data["languages"]
      copy.data["locale"] = (lang_meta && lang_meta["og_locale"]) || lang
      copy
    end
  end
end
