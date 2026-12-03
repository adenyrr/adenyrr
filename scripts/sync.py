#!/usr/bin/env python3
"""Refresh an allowlist of public repositories and an optional public feed."""
import json
import os
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
import yaml

ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/'config/public-data.json'

def fetch(url, token=None):
    if urlsplit(url).scheme != 'https':
        raise ValueError('HTTPS required')
    headers={'User-Agent':'adenyrr-profile-generator/1.0'}
    if token:
        headers['Authorization']='Bearer '+token
        headers['Accept']='application/vnd.github+json'
    with urlopen(Request(url,headers=headers),timeout=20) as r:
        body=r.read(2_000_001)
    if len(body)>2_000_000: raise ValueError('Response too large')
    return body

def safe_url(url):
    p=urlsplit(url)
    return p.scheme=='https' and bool(p.hostname) and not re.search(r'[\s<>()\\]',url)

def feed_items(raw):
    root=ET.fromstring(raw)
    out=[]
    for item in root.findall('./channel/item')+root.findall('{http://www.w3.org/2005/Atom}entry'):
        title=item.findtext('title') or item.findtext('{http://www.w3.org/2005/Atom}title') or ''
        link=item.findtext('link') or ''
        if not link:
            for node in item.findall('{http://www.w3.org/2005/Atom}link'):
                if node.get('rel','alternate')=='alternate':
                    link=node.get('href',''); break
        if title.strip() and safe_url(link): out.append({'title':' '.join(title.split())[:180],'url':link})
    return out[:5]

def main():
    old=json.loads(PATH.read_text()); new={'repositories':{},'posts':[]}; failed=False
    projects=yaml.safe_load((ROOT/'config/projects.yml').read_text())
    for project in projects:
        repo=project.get('github')
        if not repo: continue
        if not re.fullmatch(r'adenyrr/[A-Za-z0-9_.-]+',repo): raise ValueError('Repository outside public allowlist')
        try:
            # Unauthenticated API: public data only. No private metadata or tokens.
            info=json.loads(fetch('https://api.github.com/repos/'+repo))
            if info.get('private') or info.get('visibility','public')!='public': continue
            pushed=info['pushed_at']
            if not isinstance(pushed,str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z',pushed): raise ValueError('Invalid date')
            new['repositories'][repo]={'stars':int(info['stargazers_count']),'pushed_at':pushed}
        except Exception as e:
            # 404/403 may mean a repository became private: omit cached metadata.
            print(f'Could not refresh {repo}: {e}',file=sys.stderr); failed=True
            if getattr(e,'code',None) not in (403,404,410) and repo in old['repositories']:
                new['repositories'][repo]=old['repositories'][repo]
    feed=yaml.safe_load((ROOT/'config/sync.yml').read_text()).get('feed_url')
    if feed:
        try:
            new['posts']=feed_items(fetch(feed))
        except Exception as e:
            print(f'Feed refresh failed: {e}',file=sys.stderr); new['posts']=old['posts']; failed=True
    PATH.write_text(json.dumps(new,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    if failed: print('Some sources unavailable; see warnings above.',file=sys.stderr)

if __name__=='__main__': main()
