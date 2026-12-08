#!/usr/bin/env python3
"""Build the deploy folder from a wget mirror of the Webflow staging site.
Usage: python3 build.py /path/to/site-export   (run inside the repo folder)"""
import os, re, sys, shutil, subprocess, urllib.parse
SRC = sys.argv[1] if len(sys.argv) > 1 else '/workspace/drafts/babylon/site-export'
OUT = os.path.dirname(os.path.abspath(__file__))
SITE = '6a53a02b5d195b572a811359'
CDN = f'https://cdn.prod.website-files.com/{SITE}'
for d in ['assets', 'privacy-policy', 'terms-of-use']:
    shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
for f in ['index.html', 'privacy-policy.html', 'terms-of-use.html']:
    if os.path.exists(os.path.join(OUT, f)): os.remove(os.path.join(OUT, f))
for d in ['css', 'js', 'fonts', 'img', 'lottie', 'video']:
    os.makedirs(f'{OUT}/assets/{d}', exist_ok=True)
cdn = f'{SRC}/cdn.prod.website-files.com'
def cp(src, dst): shutil.copy(src, f'{OUT}/assets/{dst}')
# CSS
css = [f for f in os.listdir(f'{cdn}/{SITE}/css')][0]
txt = open(f'{cdn}/{SITE}/css/{css}', encoding='utf-8').read()
txt = re.sub(r'url\("\.\./([^"]+\.otf)"\)', r'url("../fonts/\1")', txt)
txt = txt.replace('url("../../../d3e54v103j8qbb.cloudfront.net/static/', 'url("../img/')
open(f'{OUT}/assets/css/{css}', 'w', encoding='utf-8').write(txt)
cp(f'{cdn}/{SITE}/css/../../../d3e54v103j8qbb.cloudfront.net/static/custom-checkbox-checkmark.589d534424.svg', 'img/custom-checkbox-checkmark.589d534424.svg')
for f in os.listdir(f'{cdn}/{SITE}'):
    p = f'{cdn}/{SITE}/{f}'
    if os.path.isfile(p):
        cp(p, ('fonts/' if f.endswith('.otf') else 'img/') + f)
for f in os.listdir(f'{cdn}/{SITE}/js'): cp(f'{cdn}/{SITE}/js/{f}', f'js/{f}')
cp(f'{SRC}/d3e54v103j8qbb.cloudfront.net/js/jquery-3.5.1.min.dc5e7f18c8.js?site={SITE}', 'js/jquery-3.5.1.min.dc5e7f18c8.js')
cp(f'{SRC}/ajax.googleapis.com/ajax/libs/webfont/1.6.26/webfont.js', 'js/webfont.1.6.26.js')
# video
VID = 'hero-video'
for f in os.listdir(cdn):
    if f.startswith(SITE + '%2F') or f.startswith(SITE + '%252F'):
        ext = 'mp4' if f.endswith('.mp4') else 'webm'
        cp(f'{cdn}/{f}', f'video/{VID}.{ext}')
def dl(url, dst):
    p = f'{OUT}/assets/{dst}'
    if not os.path.exists(p):
        subprocess.check_call(['curl', '-fsSL', '-o', p, url])
dl(f'{CDN}%2F6a546478b6d9c82752abf8b6_video_preview_h264%20%28online-video-cutter.com%29_poster.0000000.jpg', f'video/{VID}-poster.jpg')
shutil.copy(f'{OUT}/og/og-image.png', f'{OUT}/assets/img/og-image.png')  # link-share image (source kept in og/)
for ico in ['favicon.ico', 'webclip.png']: cp(f'{cdn}/img/{ico}', f'img/{ico}')
for n in ['6b177a846c6635ec3962b231_babylon-favicon-dark-32.png','6b177a8459d30201fc296d64_babylon-favicon-dark-16.png','6b177a84b7a9903628dc48ed_babylon-favicon-dark-apple-touch-icon.png']:
    dl(f'{CDN}/{n}', f'img/{n}')
BASE = 'https://babylonmoney.xyz'
OG_IMG = f'{BASE}/assets/img/og-image.png'
DESC = 'Babylon Money is a structured digital asset wealth management protocol designed to navigate evolving market conditions through active portfolio management, disciplined capital allocation, and systematic execution.'
OG = {  # page name -> (title, description, path)
    'index': ('Babylon.money | The Perpetual Wealth Engine', DESC, '/'),
    'privacy-policy': ('Privacy Policy | Babylon Money', 'How Babylon Money collects, uses, shares, stores and protects personal information, and the privacy rights available to website visitors and participants.', '/privacy-policy'),
    'terms-of-use': ('Terms of Use | Babylon Money', 'The Terms of Use governing access to the Babylon Money website, documentation, protocol, and related services, including eligibility, risk disclosure, and the $BABEL share structure.', '/terms-of-use'),
}
def og_tags(name):
    import html
    t, d, p = (html.escape(x, quote=True) for x in OG[name])
    alt = 'Babylon logo with the text The Perpetual Wealth Engine'
    return (f'<meta name="description" content="{d}"/>'
            f'<meta property="og:site_name" content="Babylon.money"/><meta property="og:type" content="website"/>'
            f'<meta property="og:title" content="{t}"/><meta property="og:description" content="{d}"/>'
            f'<meta property="og:url" content="{BASE}{p}"/><meta property="og:image" content="{OG_IMG}"/>'
            f'<meta property="og:image:type" content="image/png"/><meta property="og:image:width" content="1200"/>'
            f'<meta property="og:image:height" content="630"/><meta property="og:image:alt" content="{alt}"/>'
            f'<meta name="twitter:card" content="summary_large_image"/><meta name="twitter:title" content="{t}"/>'
            f'<meta name="twitter:description" content="{d}"/><meta name="twitter:image" content="{OG_IMG}"/>'
            f'<meta name="twitter:image:alt" content="{alt}"/>')
MOBILE_LOGO_CSS = '<style id="bm-mobile-logo">\n/* Mobile nav logo fit: below ~360px the logo link (.brand-nav, 108x36 on mobile portrait) was squeezed by the nav\'s flex row, and its image (object-fit:cover) cropped the word "Babylon". Scale the logo down proportionally instead of cropping it, and tighten the nav\'s horizontal spacing under 360px so it keeps close to its designed size. Tablet, mobile landscape and desktop are unchanged. */\n@media screen and (max-width:479px){\n.left-nav{min-width:0;flex:0 0 auto}\n.brand-nav{width:108px!important;height:36px!important;max-width:108px;min-width:108px;flex:0 0 108px;align-self:center;box-sizing:border-box}\n.brand-nav img{display:block;object-fit:contain;object-position:center}\n}\n@media screen and (max-width:359px){\n.master-navigation{padding-left:8px;padding-right:8px}\n.navbar-2{padding-left:8px;padding-right:8px}\n.nav-coontainer{column-gap:10px}\n.right-nav{column-gap:6px}\n.button-blue.nav-doc-button{padding-left:8px;padding-right:8px}\n}\n</style>\n'
def page(name):
    h = open(f'{SRC}/babylon-money.webflow.io/{name}.html', encoding='utf-8').read()
    # lottie json
    def lot(m):
        fn = m.group(1); dl(f'{CDN}/{fn}', f'lottie/{fn}'); return f'data-src="/assets/lottie/{fn}"'
    h = re.sub(r'data-src="https://cdn\.prod\.website-files\.com/' + SITE + r'/([^"]+\.json)"', lot, h)
    # video
    h = re.sub(r'style="background-image:url\(https://babylon-money\.webflow\.io/&quot;.*?&quot;\)"', f'style="background-image:url(/assets/video/{VID}-poster.jpg)"', h)
    h = re.sub(r'data-poster-url="[^"]*"', f'data-poster-url="/assets/video/{VID}-poster.jpg"', h)
    h = re.sub(r'data-video-urls="[^"]*"', f'data-video-urls="/assets/video/{VID}.mp4,/assets/video/{VID}.webm"', h)
    h = re.sub(r'src="\.\./cdn\.prod\.website-files\.com/[^"]*_mp4\.mp4"', f'src="/assets/video/{VID}.mp4"', h)
    h = re.sub(r'src="\.\./cdn\.prod\.website-files\.com/[^"]*_webm\.webm"', f'src="/assets/video/{VID}.webm"', h)
    # css / js / images / icons
    h = h.replace(f'../cdn.prod.website-files.com/{SITE}/css/', '/assets/css/')
    h = h.replace(f'../cdn.prod.website-files.com/{SITE}/js/', '/assets/js/')
    h = h.replace(f'../cdn.prod.website-files.com/{SITE}/', '/assets/img/')
    h = h.replace('../d3e54v103j8qbb.cloudfront.net/js/jquery-3.5.1.min.dc5e7f18c8.js%3Fsite=' + SITE, '/assets/js/jquery-3.5.1.min.dc5e7f18c8.js')
    h = h.replace('../ajax.googleapis.com/ajax/libs/webfont/1.6.26/webfont.js', '/assets/js/webfont.1.6.26.js')
    # favicons: swap Webflow default icons for the dark Babylon ones
    h = re.sub(r'<link href="\.\./cdn\.prod\.website-files\.com/img/favicon\.ico"[^>]*>', '<link href="/assets/img/6b177a846c6635ec3962b231_babylon-favicon-dark-32.png" rel="icon" type="image/png" sizes="32x32"/><link href="/assets/img/6b177a8459d30201fc296d64_babylon-favicon-dark-16.png" rel="icon" type="image/png" sizes="16x16"/>', h)
    h = re.sub(r'<link href="\.\./cdn\.prod\.website-files\.com/img/webclip\.png"[^>]*>', '<link href="/assets/img/6b177a84b7a9903628dc48ed_babylon-favicon-dark-apple-touch-icon.png" rel="apple-touch-icon"/>', h)
    h = h.replace(f"var b='{CDN}/'", "var b='/assets/img/'")
    # page links
    h = h.replace('href="index.html#"', 'href="/"').replace('href="index.html#', 'href="/#')
    h = h.replace('href="privacy-policy.html#"', 'href="/privacy-policy"').replace('href="privacy-policy.html"', 'href="/privacy-policy"')
    h = h.replace('href="terms-of-use.html#"', 'href="/terms-of-use"').replace('href="terms-of-use.html"', 'href="/terms-of-use"')
    h = re.sub(r'(rel="stylesheet" type="text/css") integrity="[^"]*" crossorigin="anonymous"', r'\1', h)
    h = h.replace('data-wf-domain="babylon-money.webflow.io" ', '')
    # link-share (Open Graph / Twitter) tags: drop any existing ones, then add ours
    h = re.sub(r'<meta\s+(?:property|name)="(?:og|twitter):[^>]*>', '', h)
    h = re.sub(r'<meta\s+(?:content="[^"]*"\s+)?name="description"[^>]*>', '', h)
    h = re.sub(r'<meta\s+content="[^"]*"\s+(?:property|name)="(?:og|twitter):[^>]*>', '', h)
    h = h.replace('</title>', '</title>' + og_tags(name), 1)
    # mobile nav logo fit (DO-side override; same CSS is in the Webflow page embeds) - idempotent
    if 'id="bm-mobile-logo"' not in h:
        h = h.replace('</head>', MOBILE_LOGO_CSS + '</head>', 1)
    return h
for name, paths in [('index', ['index.html']), ('privacy-policy', ['privacy-policy.html', 'privacy-policy/index.html']), ('terms-of-use', ['terms-of-use.html', 'terms-of-use/index.html'])]:
    h = page(name)
    for p in paths:
        os.makedirs(os.path.dirname(f'{OUT}/{p}') or OUT, exist_ok=True)
        open(f'{OUT}/{p}', 'w', encoding='utf-8').write(h)
shutil.copy(f'{OUT}/index.html', f'{OUT}/404.html')
print('ok')
