# Run against production after Cloudflare Pages reports a successful deployment.

# Both www URLs must point to the same HTTPS apex URL in one hop.
GET http://www.albertogrespan.com/blog/jQuery-scrollTo-with-pushState/?smoke=preserve
[Options]
location: false
max-time: 6s
HTTP 301
Location: https://albertogrespan.com/blog/jQuery-scrollTo-with-pushState/?smoke=preserve

GET https://www.albertogrespan.com/blog/jQuery-scrollTo-with-pushState/?smoke=preserve
[Options]
location: false
max-time: 6s
HTTP 301
Location: https://albertogrespan.com/blog/jQuery-scrollTo-with-pushState/?smoke=preserve

# The exact redirect target returns the post, with no second redirect.
GET https://albertogrespan.com/blog/jQuery-scrollTo-with-pushState/?smoke=preserve
[Options]
location: false
max-time: 6s
HTTP 200
[Asserts]
xpath "normalize-space(//div[@id='post']/h1)" == "jQuery scrollTo with pushState"
xpath "string(//head/link[@rel='canonical']/@href)" == "https://albertogrespan.com/blog/jQuery-scrollTo-with-pushState/"

# Missing pages and assets should serve the custom error, not the homepage.
GET https://albertogrespan.com/__smoke-test-not-found__/
[Options]
max-time: 6s
HTTP 404
[Asserts]
header "Content-Type" startsWith "text/html"
xpath "normalize-space(//main[contains(@class,'not-found')]/h1)" == "404: Page not found"

GET https://albertogrespan.com/__smoke-test-not-found__.css
[Options]
max-time: 6s
HTTP 404
[Asserts]
header "Content-Type" startsWith "text/html"
xpath "normalize-space(//main[contains(@class,'not-found')]/h1)" == "404: Page not found"

# Check sitemap discovery, namespace, and a few known URLs.
GET https://albertogrespan.com/robots.txt
[Options]
max-time: 6s
HTTP 200
[Asserts]
body matches "(?mi)^Sitemap:[ \\t]*https://albertogrespan\\.com/sitemap\\.xml[ \\t\\r]*$"

GET https://albertogrespan.com/sitemap.xml
[Options]
max-time: 6s
HTTP 200
[Asserts]
header "Content-Type" startsWith "application/xml"
xpath "namespace-uri(/*)" == "http://www.sitemaps.org/schemas/sitemap/0.9"
xpath "/_:urlset/_:url/_:loc[.='https://albertogrespan.com/']" exists
xpath "/_:urlset/_:url/_:loc[.='https://albertogrespan.com/blog/']" exists
xpath "/_:urlset/_:url/_:loc[.='https://albertogrespan.com/blog/jQuery-scrollTo-with-pushState/']" exists

# Home and blog advertise their respective RSS feeds in the document head.
GET https://albertogrespan.com/
[Options]
max-time: 6s
HTTP 200
[Asserts]
xpath "string(//head/link[@rel='canonical']/@href)" == "https://albertogrespan.com/"
xpath "string(//head/link[@rel='alternate' and @type='application/rss+xml']/@href)" == "https://albertogrespan.com/index.xml"

GET https://albertogrespan.com/blog/
[Options]
max-time: 6s
HTTP 200
[Asserts]
xpath "string(//head/link[@rel='canonical']/@href)" == "https://albertogrespan.com/blog/"
xpath "string(//head/link[@rel='alternate' and @type='application/rss+xml']/@href)" == "https://albertogrespan.com/blog/index.xml"

# These assertions check feed signals, not strict XML validity.
GET https://albertogrespan.com/index.xml
[Options]
max-time: 6s
HTTP 200
[Asserts]
header "Content-Type" startsWith "application/xml"
xpath "normalize-space(/rss[@version='2.0']/channel/link)" == "https://albertogrespan.com/"
xpath "/rss/channel/item/title" count > 0

GET https://albertogrespan.com/blog/index.xml
[Options]
max-time: 6s
HTTP 200
[Asserts]
header "Content-Type" startsWith "application/xml"
xpath "normalize-space(/rss[@version='2.0']/channel/link)" == "https://albertogrespan.com/blog/"
xpath "/rss/channel/item/title" count > 0
