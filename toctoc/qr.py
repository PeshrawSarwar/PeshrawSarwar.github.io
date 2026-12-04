#!/usr/bin/env python3
"""Put a QR code for the live site into pitch.html.  Usage: python3 qr.py https://example.org/toctoc"""
import re, sys, pathlib, segno
url = sys.argv[1].strip()
here = pathlib.Path(__file__).parent
svg = segno.make(url, error='m').svg_inline(scale=1, border=1, dark='#1e3a30', light='#ffffff', omitsize=True)
(here / 'media' / 'qr.svg').write_text(svg, encoding='utf-8')
p = here / 'pitch.html'
s = p.read_text(encoding='utf-8')
s, n = re.subn(r'<template id="qr-tpl"[^>]*>.*?</template>', f'<template id="qr-tpl" data-url="{url}">{svg}</template>', s, flags=re.S)
assert n == 1, 'qr template not found in pitch.html'
p.write_text(s, encoding='utf-8')
print('QR set for', url)
