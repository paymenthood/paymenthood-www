# Makes the merchant API reference's pages, one per resource, at /developer/api/<version>/<resource>/, from
# _data/developer/api_pages.yml: each with its operations from _data/developer/merchant_api.json (written by
# scripts/developer-api.mjs) and every type they use, so no page carries the whole API (owner, 2026-12-02: the
# reference was one very long page). An operation's resource is its controller, the part of its id before "_"
# (Payments_Create is Payments), which api_pages.yml lists under `tags`. An operation no page claims stops the
# build, so a new controller never drops out of the reference unseen; a page none of whose controllers has an
# operation in the data is not made.
#
# The pages have no `i18n:` key, so i18n-pages.rb never clones them: English only, as every developer page. Their
# body is _includes/developer-api-resource.html. The plugin also leaves, for the reference's index (/developer/api/)
# and the developer menu (_includes/developer-nav.html):
#   site.data["developer"]["api_reference"]  the versions, each with its pages, each with its operations and types, and
#                                            "named", true where there are two versions or more (a version's title shows
#                                            only then)
#   site.data["developer"]["api_forward"]    "op-<id>" and "type-<name>" to the page that shows it, which the index
#                                            uses to send a link of the one-page reference (#op-..., #type-...) on
# Every operation gets "short_path", its path without its version's base ("/payments/{paymentId}"; "/" for the base),
# or its whole path where it starts elsewhere ("/v1/providers"); its "summary", what it does, is the API's own, from the
# data (its id where it has none). A page and a version count the paths shown whole ("whole_paths") and those under the
# base ("base_paths"), and a page its operations that take no shop's key ("keyless", the data's "key" false), so their
# words say where a path starts and when a request carries a key.
module PhDeveloperApi
  class Generator < Jekyll::Generator
    safe false
    priority :high

    def generate(site)
      developer = site.data["developer"] || {}
      api = developer["merchant_api"]
      config = developer["api_pages"]
      return unless api && config

      operations = api["groups"].flat_map { |g| g["operations"] }
      types = api["types"].to_h { |t| [t["name"], t] }
      claimed = {}
      versions = []
      config.each do |version|
        pages = []
        version["pages"].each do |entry|
          ops = operations.select { |op| entry["tags"].include?(controller(op)) }
          next if ops.empty?

          ops.each do |op|
            claimed[op["id"]] = true
            op["short_path"] = short_path(op["path"], version["base"])
            op["summary"] ||= op["id"]
          end
          whole = ops.count { |op| !under?(op["path"], version["base"]) }
          pages << { "slug" => entry["slug"], "title" => entry["title"],
                     "url" => "/developer/api/#{version['slug']}/#{entry['slug']}/",
                     "operations" => ops, "types" => used_types(ops, types),
                     "whole_paths" => whole, "base_paths" => ops.size - whole,
                     "keyless" => ops.count { |op| op["key"] == false } }
        end
        unless pages.empty?
          versions << version.merge("pages" => pages, "whole_paths" => pages.sum { |entry| entry["whole_paths"] })
        end
      end

      missing = operations.reject { |op| claimed[op["id"]] }
      unless missing.empty?
        raise Jekyll::Errors::FatalException,
              "developer-api-pages: no page in _data/developer/api_pages.yml claims " +
              missing.map { |op| "#{op['id']} (controller #{controller(op)})" }.join(", ")
      end

      forward = {}
      versions.each do |version|
        version["pages"].each do |entry|
          entry["operations"].each { |op| forward["op-#{op['id']}"] ||= entry["url"] }
          entry["types"].each { |type| forward["type-#{type['name']}"] ||= entry["url"] }
        end
      end
      # a version is named (Version 1, Version 2) only once there are two: while the API has one, its pages, the menu and
      # the titles name none (owner, 2026-12-12: "we don't have any other version yet, so mention version 1 means nothing")
      versions.each { |version| version["named"] = versions.size > 1 }
      developer["api_reference"] = versions
      developer["api_forward"] = forward

      versions.each do |version|
        version["pages"].each_with_index do |entry, i|
          previous = i.positive? ? version["pages"][i - 1] : nil
          site.pages << page(site, version, entry, previous, version["pages"][i + 1])
        end
      end
    end

    private

    def controller(op)
      op["id"].split("_").first
    end

    # a path as the endpoint lists show it: without its version's base ("/" for the base itself), or whole where it starts
    # elsewhere, as the providers' list and a store's connect do
    def short_path(path, base)
      return path unless under?(path, base)

      short = path.delete_prefix(base)
      short.empty? ? "/" : short
    end

    def under?(path, base)
      path == base || path.start_with?("#{base}/")
    end

    # Every type the operations name, in their parameters, bodies and answers, and every type those types' fields name,
    # by name: a reader looks a type up, and a page shows at most a few dozen.
    def used_types(ops, types)
      seen = {}
      queue = ops.flat_map do |op|
        op["params"].map { |p| p["ref"] } + [op.dig("body", "ref")] + op["responses"].map { |r| r["ref"] }
      end
      until queue.empty?
        name = queue.shift
        next if name.nil? || seen[name] || !types[name]

        seen[name] = types[name]
        queue.concat(types[name]["fields"].map { |f| f["ref"] })
      end
      seen.values.sort_by { |t| t["name"].downcase }
    end

    def page(site, version, entry, previous, following)
      dir = entry["url"].delete_prefix("/").delete_suffix("/")
      page = Jekyll::PageWithoutAFile.new(site, site.source, dir, "index.html")
      page.content = "{% include developer-api-resource.html %}"
      page.data["layout"] = "none"
      named = version["named"] ? " (#{version['title'].downcase})" : ""
      page.data["title"] = "#{entry['title']} API reference#{named}"
      page.data["description"] = "#{entry['title']} in PaymentHood's merchant API#{named}: " \
                                 "each operation's parameters, body and answer, and the types they use."
      page.data["api_version"] = version
      page.data["api_page"] = entry
      page.data["api_previous"] = previous
      page.data["api_next"] = following
      page
    end
  end

  # The API's words link an operation or a type as "#op-<id>" or "#type-<name>" (scripts/developer-api.mjs makes a doc
  # comment's link to the reference's index such an anchor): on a resource page, such a link to one another page shows is
  # sent to that page.
  Jekyll::Hooks.register :pages, :post_render do |page|
    next unless page.data["api_page"]

    forward = page.site.data.dig("developer", "api_forward") || {}
    ids = page.output.scan(/\bid="([^"]+)"/).flatten.to_h { |id| [id, true] }
    page.output = page.output.gsub(/href="#((?:op|type)-[^"]+)"/) do
      id = Regexp.last_match(1)
      ids[id] || !forward[id] ? %(href="##{id}") : %(href="#{forward[id]}##{id}")
    end
  end
end
