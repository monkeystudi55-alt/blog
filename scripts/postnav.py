#!/usr/bin/env python3
"""모든 글 하단의 이전 글·다음 글 링크를 index.html 글 목록 순서대로 다시 씁니다.
새 글을 index.html 목록 맨 위에 넣은 뒤 `python3 scripts/postnav.py` 를 실행하세요.
각 글의 </article> 바로 앞 <!-- postnav --> ... <!-- /postnav --> 구간만 바꿉니다."""
import re, pathlib, html
root = pathlib.Path(__file__).resolve().parent.parent
idx = (root / 'index.html').read_text(encoding='utf-8')
ul = idx[idx.index('<ul class="posts">'):]
ul = ul[:ul.index('</ul>')]
items = re.findall(r'<li><a href="/posts/([^/]+)/">(.*?)</a><div class="meta">(제\d+화)', ul)
items.reverse()  # 목록은 최신이 위 → 오래된 순으로
def link(cls, label, it):
    slug, title, no = it
    return f'<a class="{cls}" href="/posts/{slug}/"><span class="k">{label}</span><span class="t">{no} · {title}</span></a>'
for i, it in enumerate(items):
    slug = it[0]
    p = root / 'posts' / slug / 'index.html'
    s = p.read_text(encoding='utf-8')
    prev = link('prev', '← 이전 글', items[i-1]) if i > 0 else '<span class="prev none"></span>'
    nxt = link('nextp', '다음 글 →', items[i+1]) if i + 1 < len(items) else '<span class="nextp none"><span class="k">다음 글</span><span class="t">준비 중입니다</span></span>'
    block = f'<!-- postnav -->\n  <nav class="postnav" aria-label="이전 글, 다음 글">{prev}{nxt}</nav>\n  <p class="tolist"><a href="/">전체 글 목록</a></p>\n  <!-- /postnav -->'
    if '<!-- postnav -->' in s:
        s = re.sub(r'<!-- postnav -->.*?<!-- /postnav -->', lambda m: block, s, flags=re.S)
    else:
        s = s.replace('</article>', '  ' + block + '\n</article>', 1)
    p.write_text(s, encoding='utf-8')
    print(slug, '←', items[i-1][0] if i else '-', '→', items[i+1][0] if i + 1 < len(items) else '-')
