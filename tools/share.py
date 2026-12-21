#!/usr/bin/env python3
"""문서 하나를 깃헙에 올릴 수 있게 연다(레위님이 공유하자고 할 때만): python3 tools/share.py <slug>
share=on 으로 바꾸고, .git/info/exclude 에 !/<slug>/ 를 붙이고, 목록을 다시 만들어 git add 까지. commit · push 는 따로."""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = sys.argv[1]
f = os.path.join(ROOT, slug, 'index.html')
if not re.fullmatch(r'[a-z0-9]{8}', slug) or not os.path.isfile(f):
    sys.exit('그런 문서가 없습니다: ' + slug)
s = open(f, encoding='utf-8').read()
s, n = re.subn(r'(<meta\s+name="web-doc-share"\s+content=")[^"]*"', r'\g<1>on"', s)
if not n:
    sys.exit('web-doc-share meta 가 없습니다')
open(f, 'w', encoding='utf-8').write(s)
ex = os.path.join(ROOT, '.git', 'info', 'exclude')
line = '!/%s/' % slug
if line not in open(ex, encoding='utf-8').read().split('\n'):
    open(ex, 'a', encoding='utf-8').write(line + '\n')
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'build_list.py')], check=True)
subprocess.run(['git', '-C', ROOT, 'add', slug, 'list.json'], check=True)
print('https://mc0ding.github.io/web_doc/%s/' % slug)
