#!/usr/bin/env python3
"""Deterministically render the VOID profile from local configuration."""
import argparse
import json
from pathlib import Path
import re
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from void_art import render
ROOT=Path(__file__).resolve().parents[1]

def load(name):
    return yaml.safe_load((ROOT/'config'/(name+'.yml')).read_text())

def md(value):
    return re.sub(r'([\\`*_\[\]<>|])',r'\\\1',str(value).replace('\n',' '))

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
    profile,projects,stack,operations,credentials,theme=[load(n) for n in ('profile','projects','stack','operations','credentials','theme')]
    data=json.loads((ROOT/'config/public-data.json').read_text())
    posts=[{'title':md(p['title']),'url':p['url']} for p in data['posts']]
    env=Environment(loader=FileSystemLoader(ROOT/'templates'),undefined=StrictUndefined,keep_trailing_newline=True,trim_blocks=True,lstrip_blocks=True)
    readme=env.get_template('README.md.j2').render(profile=profile,projects=projects,stack=stack,operations=operations,credentials=credentials,repositories=data['repositories'],posts=posts)
    outputs={'README.md':readme}
    for mode,c in theme.items():
        outputs[f'assets/void-{mode}.svg']=render(c,profile,projects,stack,credentials,data['repositories'])
        outputs[f'assets/void-{mode}-still.svg']=render(c,profile,projects,stack,credentials,data['repositories'],static=True)
    stale=[]
    for name,value in outputs.items():
        path=ROOT/name
        if args.check:
            if not path.exists() or path.read_text()!=value: stale.append(name)
        else: path.write_text(value)
    if stale: raise SystemExit('Regenerate: '+', '.join(stale))
    print('Verified' if args.check else 'Generated',len(outputs),'files')

if __name__=='__main__': main()
