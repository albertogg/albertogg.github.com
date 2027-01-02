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

Once Cloudflare Pages reports a successful **production** deployment, run
this from the repository root with [Hurl 8.1.0][hurl-release] on your `PATH`:

    hurl --test tests/production.hurl

Or, once the workflow is on the default branch, go to **Actions → Production
smoke test → Run workflow**. Select the default branch and check the box
confirming Cloudflare Pages shows production deployed successfully. This
workflow runs only on manual dispatch, not on pushes or a schedule.

The suite makes 11 read-only GET requests to check `www` redirects, canonicals,
custom 404s, robots.txt, the sitemap, and home and blog RSS discovery and feeds.
Hurl exits nonzero on failure. The XML assertions check expected content and
structure, but do not establish XML well-formedness or schema validity. No
credentials or local server are needed. This checks the live site independently
of the local `hugo --gc --minify` build.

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
[hurl-release]: https://github.com/Orange-OpenSource/hurl/releases/tag/8.1.0
[mit]: https://choosealicense.com/licenses/mit/
[cc]: https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode
