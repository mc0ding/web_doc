#!/usr/bin/env python3
"""web_doc 목록(list.json)을 만든다. 폴더마다 <slug>/index.html 하나 = 문서 하나.
문서 머리의 meta: web-doc-project · web-doc-date · web-doc-share(on/off). 제목은 <title>.
올리기 전에 돌린다: python3 tools/build_list.py"""
import json, os, re, html, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def meta(s, name):
    m = re.search(r'<meta\s+name="%s"\s+content="([^"]*)"' % re.escape(name), s)
    return html.unescape(m.group(1)) if m else ''
# 깃헙에 올리는 문서만(나머지 폴더는 .git/info/exclude 로 막혀 맥·SHAMAR 에서만 보인다, 12-21)
shared = set(subprocess.run(['git', '-C', ROOT, 'ls-files', '--cached', '--others', '--exclude-standard', '*/index.html'],
                            capture_output=True, text=True, check=True).stdout.split())
docs = []
for d in sorted(os.listdir(ROOT)):
    f = os.path.join(ROOT, d, 'index.html')
    if d.startswith(('.', '_')) or d in ('tools',) or not os.path.isfile(f):
        continue
    if d + '/index.html' not in shared:
        continue
    s = open(f, encoding='utf-8').read()
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    docs.append({'slug': d, 'title': html.unescape(t.group(1).strip()) if t else d,
                 'project': meta(s, 'web-doc-project'), 'date': meta(s, 'web-doc-date'),
                 'share': meta(s, 'web-doc-share') == 'on'})
docs.sort(key=lambda x: x['date'], reverse=True)
with open(os.path.join(ROOT, 'list.json'), 'w', encoding='utf-8') as o:
    json.dump({'docs': docs}, o, ensure_ascii=False, indent=1)
print(len(docs), 'docs')
