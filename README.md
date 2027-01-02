# Blog

My personal blog, hosted on [Cloudflare pages][pages].

## Installation

This blog is generated using Hugo.

Installing on macOS:

    brew install hugo

## Start the server

Start the Hugo server:

    ./blog server

Draft or undraft, these are Hugo archetypes so the generation is straightforward
using the following command:

    ./blog draft <draft-name>
    ./blog undraft <draft-name>

## Production smoke test

After Cloudflare Pages finishes deploying, run this from the repository root
with Python 3.8 or later:

    python3 scripts/smoke-test.py

The test makes 11 read-only GET requests to the public site to check the `www`
redirects, the legacy post canonical, 404s, robots.txt, the sitemap, and the home
and blog RSS feeds and their discovery links. It prints `PASS` or `FAIL` for
each check and exits nonzero on failure. No credentials or local server are
needed. Run it independently of `hugo --gc --minify`, which only checks the
local build.

## Social preview images

Pages use the site's default social card unless the `images` front matter list
specifies an override. Open Graph and Twitter use the first image in the list.
Use a page bundle filename, a path from the site's `static/` directory (such as
`/images/MyPreview.jpg`), or an absolute HTTPS image URL.

## License

This project runs with two licenses one for the content and one for the code.

- All the code is under the [MIT][mit] license.
- All the blog posts are under [Creative Commons
  Attribution-NonCommercial-ShareAlike 4.0 International License.][cc] license.

[pages]: https://pages.cloudflare.com
[mit]: https://choosealicense.com/licenses/mit/
[cc]: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode
