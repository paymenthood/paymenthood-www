# Writes a value a template inserts into a page's copy (a count, a step number, a date, a year, a
# list of names) as the page's language writes it. The strings in _data/i18n/<lang>/ come with
# their own digits and commas (vh_translator/prompts/<lang>.prompt.txt); these filters are for what
# the template adds to them:
#
#   {{ d.methods | size | localize_digits }}     "۵" on a Persian page, "5" on every other
#   {{ d.currencies | localize_join }}           "NGN، GHS" in Persian and Arabic, "NGN、GHS" in
#                                                Chinese, "NGN, GHS" in every other language
#
# Only Persian writes its own digits (fa.prompt.txt: Persian digits, ٪ for %); Arabic keeps
# Western digits (ar.prompt.txt). localize_digits takes a number or a plain-text value only, never
# code, a URL, an attribute, a version or a name with a number in it (Joomla 4, ISO 27001, v0).
# Both take the page's language, or the one given as their argument.
module PhI18nFormat
  DIGITS = { "fa" => ["0123456789%", "۰۱۲۳۴۵۶۷۸۹٪"] }.freeze
  LIST_SEPARATORS = { "fa" => "، ", "ar" => "، ", "zh" => "、" }.freeze

  def self.lang(context, given)
    return given.to_s unless given.to_s.empty?

    page = context.registers[:page] || {}
    (page["lang"] || "en").to_s
  end

  def localize_digits(input, lang = nil)
    from, to = DIGITS[PhI18nFormat.lang(@context, lang)]
    return input if to.nil? || input.nil?

    input.to_s.tr(from, to)
  end

  def localize_join(input, lang = nil)
    separator = LIST_SEPARATORS.fetch(PhI18nFormat.lang(@context, lang), ", ")
    return input.to_s unless input.respond_to?(:map)

    input.map(&:to_s).join(separator)
  end
end

Liquid::Template.register_filter(PhI18nFormat)
