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
