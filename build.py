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
for ico in ['favicon.ico', 'webclip.png']: cp(f'{cdn}/img/{ico}', f'img/{ico}')
for n in ['6b177a846c6635ec3962b231_babylon-favicon-dark-32.png','6b177a8459d30201fc296d64_babylon-favicon-dark-16.png','6b177a84b7a9903628dc48ed_babylon-favicon-dark-apple-touch-icon.png']:
    dl(f'{CDN}/{n}', f'img/{n}')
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
    return h
for name, paths in [('index', ['index.html']), ('privacy-policy', ['privacy-policy.html', 'privacy-policy/index.html']), ('terms-of-use', ['terms-of-use.html', 'terms-of-use/index.html'])]:
    h = page(name)
    for p in paths:
        os.makedirs(os.path.dirname(f'{OUT}/{p}') or OUT, exist_ok=True)
        open(f'{OUT}/{p}', 'w', encoding='utf-8').write(h)
shutil.copy(f'{OUT}/index.html', f'{OUT}/404.html')
print('ok')
