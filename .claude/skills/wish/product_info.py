"""Print what a product link points to: title, price, the variant it selects, and photo URLs.

Usage: python3 -I product_info.py <url> [out_dir]

With out_dir, it also saves the page's video (Facebook reels/videos) as out_dir/video.mp4
so frames can be pulled from it. Standard library only.
"""
import html
import json
import re
import sys
import urllib.parse
import urllib.request

BROWSER = (
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 '
    '(KHTML, like Gecko) Chrome/126.0 Safari/537.36'
)
BOT = 'facebookexternalhit/1.1'  # many stores serve their preview tags to this


def get(url, agent):
    req = urllib.request.Request(
        url, headers={'User-Agent': agent, 'Accept': 'text/html,application/json', 'Accept-Language': 'es-MX,en;q=0.8'}
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.geturl(), r.read().decode('utf-8', 'ignore')
    except urllib.error.HTTPError as e:
        return e.code, url, ''
    except Exception as e:  # network trouble
        return 0, url, str(e)


def shopify(url):
    """Shopify stores answer /products/<handle>.json with every variant and photo."""
    parts = urllib.parse.urlsplit(url)
    m = re.search(r'/products/([^/?#]+)', parts.path)
    if not m:
        return False
    variant = urllib.parse.parse_qs(parts.query).get('variant', [None])[0]
    status, _, body = get(f'{parts.scheme}://{parts.netloc}/products/{m.group(1)}.json', BROWSER)
    try:
        p = json.loads(body)['product']
    except Exception:
        print(f'shopify json: HTTP {status}, not readable')
        return False
    images = {i['id']: i['src'] for i in p['images']}
    print('SHOPIFY', p['title'], '| vendor:', p.get('vendor'))
    for v in p['variants']:
        mark = '  <-- the link selects this' if str(v['id']) == variant else ''
        print(f"  variant {v['id']}: {v['title']} | {v['price']} | photo {images.get(v.get('image_id'), '-')}{mark}")
    print('  photos:')
    for i in p['images'][:12]:
        print('   ', i['src'], f"{i.get('width')}x{i.get('height')}")
    return True


def meta(url, out_dir):
    for agent in (BOT, BROWSER):
        status, final, s = get(url, agent)
        print(f'\nHTTP {status} as {agent.split("/")[0]} -> {final}')
        if status != 200 or not s:
            continue
        title = re.search(r'<title[^>]*>([^<]*)', s)
        print('title:', html.unescape(title.group(1)).strip() if title else '-')
        for k in ('og:title', 'og:description', 'og:image', 'product:price:amount', 'og:price:amount', 'og:price:currency'):
            m = re.search(r'(?:property|name)="%s"\s+content="([^"]*)"' % re.escape(k), s)
            if m:
                print(f'{k}: {html.unescape(m.group(1))[:500]}')
        for m in re.finditer(r'"price"\s*:\s*"?([0-9][0-9.,]*)', s):
            print('price in page data:', m.group(1))
            break
        # Facebook ads: the "Shop now" button target and the text on it
        targets = {
            urllib.parse.unquote(urllib.parse.unquote(t.replace('\\u0025', '%'))).replace('\\/', '/')
            for t in re.findall(r'l\.facebook\.com\\?/l\.php\?u=([^"&]+)', s)
        }
        for t in targets:
            print('links out to:', t)
        for k in ('link_title', 'link_description', 'link_display'):
            for v in sorted(set(re.findall(r'"%s":"([^"]*)"' % k, s)))[:3]:
                print(f'{k}: {v}')
        video = re.search(r'"browser_native_hd_url":"([^"]+)"', s) or re.search(r'"browser_native_sd_url":"([^"]+)"', s)
        if video and out_dir:
            src = json.loads('"' + video.group(1) + '"')
            with urllib.request.urlopen(urllib.request.Request(src, headers={'User-Agent': BROWSER}), timeout=60) as r:
                open(f'{out_dir}/video.mp4', 'wb').write(r.read())
            print(f'video saved: {out_dir}/video.mp4')
        return


if __name__ == '__main__':
    url = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else None
    if not shopify(url):
        meta(url, out)
