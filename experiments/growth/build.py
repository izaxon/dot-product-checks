"""Embed the same growth engine in an offline page. No browser dependencies."""
from score import root
law=(root/'law.cjs').read_text(encoding='utf-8')
code=law[law.index('const V='):law.index('function adjacent')]
html=(root/'lab.html.in').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'vaxande-rum.html').write_text(html.replace('/*LAW*/',code),encoding='utf-8')
