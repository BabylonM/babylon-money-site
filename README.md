# babylon-money-site

Static copy of the Babylon.money Webflow site, hosted on DigitalOcean App Platform.

Redeploy after Webflow changes: publish in Webflow, re-mirror https://babylon-money.webflow.io with wget, run `python3 build.py <mirror-folder>`, commit and push to main. App Platform redeploys automatically.

## Link-share image (Open Graph / Twitter card)

`og/og-image.png` (1200x630, source `og/og-source.html`, uses the site's own logo, General Sans font and hero poster) is copied to `assets/img/og-image.png` by `build.py`, which also writes the `description`, `og:*` and `twitter:*` tags into every page's head (absolute URLs on https://babylonmoney.xyz). To change the image, edit `og/og-source.html`, render it at 1200x630 with headless Chrome to `og/og-image.png`, then rebuild. Social sites cache previews; re-scrape with their card validators after changing it.
