#!/usr/bin/env python3
"""Read-only smoke checks for the public Cloudflare Pages deployment."""

from html.parser import HTMLParser
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import urljoin
from urllib.request import HTTPRedirectHandler, build_opener
from xml.etree import ElementTree as ET

SITE = "https://albertogrespan.com"
LEGACY = "/blog/jQuery-scrollTo-with-pushState/"
QUERY = "?smoke=preserve"
MISSING = "/__smoke-test-not-found__"
SITEMAP = SITE + "/sitemap.xml"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.in_head = False
        self.links = []
        self.custom_404 = False
        self.feed(body.decode("utf-8", errors="replace"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "head":
            self.in_head = True
        elif tag == "link" and self.in_head:
            self.links.append(attrs)
        elif tag == "main" and "not-found" in (attrs.get("class") or "").split():
            self.custom_404 = True

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False

    def hrefs(self, rel, media_type=None):
        return [link.get("href") or "" for link in self.links
                if rel in (link.get("rel") or "").lower().split()
                and (media_type is None or link.get("type") == media_type)]


class SmokeTest:
    def __init__(self):
        self.failed = False
        self.opener = build_opener(NoRedirect())
        # Identify this check; production rejects the default Python-urllib agent.
        self.opener.addheaders = [("User-Agent", "albertogg-site-smoke/1.0")]

    def check(self, ok, label, detail=""):
        if not ok:
            self.failed = True
        result = "PASS" if ok else "FAIL"
        suffix = f": {detail}" if not ok and detail else ""
        print(f"{result} {label}{suffix}", flush=True)
        return ok

    def get(self, url, status, *, read_body=True):
        label = f"GET {url} → {status}"
        try:
            try:
                response = self.opener.open(url, timeout=4)
            except HTTPError as error:
                # 301 and 404 are useful responses, not transport failures.
                response = error
            with response:
                if response.code != status:
                    self.check(False, label, f"got {response.code}")
                    return None
                body = response.read() if read_body else b""
                self.check(True, label)
                return response.headers, body
        except (OSError, HTTPException) as error:
            self.check(False, label, str(error))
        return None

    def xml(self, url):
        if response := self.get(url, 200):
            try:
                root = ET.fromstring(response[1])
            except ET.ParseError as error:
                self.check(False, f"{url} is well-formed XML", str(error))
            else:
                self.check(True, f"{url} is well-formed XML")
                return root
        return None


def main():
    test = SmokeTest()
    target = SITE + LEGACY + QUERY
    for scheme in ("http", "https"):
        source = f"{scheme}://www.albertogrespan.com{LEGACY}{QUERY}"
        if response := test.get(source, 301, read_body=False):
            locations = response[0].get_all("Location", [])
            test.check(locations == [target], f"{scheme} www redirects directly to {target}",
                       f"got Location {locations!r}")

    # The exact Location must return 200 without a second redirect.
    if response := test.get(target, 200):
        canonicals = Page(response[1]).hrefs("canonical")
        test.check(canonicals == [SITE + LEGACY], f"legacy post canonical is {SITE + LEGACY}",
                   f"got {canonicals!r}")

    if response := test.get(SITE + MISSING + "/", 404):
        headers, body = response
        test.check(headers.get_content_type() == "text/html"
                   and Page(body).custom_404 and b"404: Page not found" in body,
                   "missing page serves custom 404 HTML (not the homepage)")
    test.get(SITE + MISSING + ".css", 404, read_body=False)

    if response := test.get(SITE + "/robots.txt", 200):
        declarations = []
        for line in response[1].decode("utf-8", errors="replace").splitlines():
            key, _, value = line.split("#", 1)[0].partition(":")
            if key.strip().lower() == "sitemap":
                declarations.append(value.strip())
        test.check(SITEMAP in declarations, f"robots.txt declares {SITEMAP}",
                   f"got {declarations!r}")

    if (root := test.xml(SITEMAP)) is not None:
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        if test.check(root.tag == f"{{{ns['s']}}}urlset", "sitemap is a sitemap.org urlset",
                      f"got {root.tag!r}"):
            urls = {loc.text for loc in root.findall("s:url/s:loc", ns)}
            for path in ("/", "/blog/", LEGACY, "/resume/"):
                test.check(SITE + path in urls, f"sitemap includes {path}")
            test.check(SITE + "/blog" not in urls, "sitemap omits slashless /blog")

    for path in ("/", "/blog/"):
        page_url = SITE + path
        feed_url = page_url + "index.xml"
        if response := test.get(page_url, 200):
            links = Page(response[1]).hrefs("alternate", "application/rss+xml")
            test.check(feed_url in [urljoin(page_url, href) for href in links],
                       f"{path} advertises RSS at {feed_url}", f"got {links!r}")
        if (root := test.xml(feed_url)) is not None:
            test.check(root.tag == "rss" and root.get("version") == "2.0"
                       and root.findtext("channel/link") == page_url
                       and root.find("channel/item") is not None,
                       f"{feed_url} is an RSS 2.0 feed for {path} with items")

    return int(test.failed)


if __name__ == "__main__":
    raise SystemExit(main())
