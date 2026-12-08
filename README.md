# babylon-money-site

Static copy of the Babylon.money Webflow site, hosted on DigitalOcean App Platform.

Redeploy after Webflow changes: publish in Webflow, re-mirror https://babylon-money.webflow.io with wget, run `python3 build.py <mirror-folder>`, commit and push to main. App Platform redeploys automatically.

## Link-share image (Open Graph / Twitter card)

`og/og-image.png` (1200x630, source `og/og-source.html`, uses the site's own logo, General Sans font and hero poster) is copied to `assets/img/og-image.png` by `build.py`, which also writes the `description`, `og:*` and `twitter:*` tags into every page's head (absolute URLs on https://babylonmoney.xyz). To change the image, edit `og/og-source.html`, render it at 1200x630 with headless Chrome to `og/og-image.png`, then rebuild. Social sites cache previews; re-scrape with their card validators after changing it.

## Deploying (DigitalOcean App Platform quirk)

The app uses a public git source (no DigitalOcean GitHub app). App Platform remembers the commit it first resolved for each branch *name*, so re-deploying `main` (or any branch it has seen) rebuilds the old commit. To ship new commits: push them to `main`, push the same commit to a branch name the app has never seen (`git push origin main:refs/heads/release-<shorthash>`), and update the app spec's `static_sites[0].git.branch` to that branch (connector `apps/apps-update`, or the control panel). Confirm with the `source_commit_hash` of the deployment or the `Checking out commit ...` line in the build log. Live app is currently on branch `release-924a01a`.

## Mobile nav logo fit

On phones narrower than about 360px the nav logo link (`.brand-nav`, 108x36 on mobile portrait) was squeezed by the nav's flex row, and the image (`object-fit: cover`) cropped the word "Babylon" (it read "Babyl" at 320px). The fix is a `<style id="bm-mobile-logo">` block placed just before `</head>`: at <=479px the logo keeps its 452:149 proportions and scales down as a whole instead of being cropped; at <=359px the nav's horizontal padding, gaps and the Documentation button's side padding are tightened so the logo stays close to 108x36 (105x34.6 at 320px). `build.py` injects this block on every rebuild (skipped if the page already has it). The same block was added to the Webflow page embeds (Home, Privacy Policy, Terms of Use) as a draft; once Andy publishes and the site is re-mirrored, the two copies are identical, so nothing doubles up.
