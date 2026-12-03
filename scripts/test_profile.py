import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sync import feed_items,safe_url
from generate import md

ROOT=Path(__file__).resolve().parents[1]

class ProfileTests(unittest.TestCase):
    def test_svgs(self):
        for p in (ROOT/'assets').glob('*.svg'):
            root=ET.parse(p).getroot()
            self.assertTrue(root.tag.endswith('svg'))
            self.assertNotIn('<script',p.read_text())
            self.assertNotIn('href="http',p.read_text())
    def test_readme(self):
        readme=(ROOT/'README.md').read_text()
        for mode in ('dark','light'):
            for suffix in ('','-still'):
                name=f'assets/void-{mode}{suffix}.svg'
                self.assertIn(name,readme); self.assertTrue((ROOT/name).is_file())
        self.assertIn('Calamares',readme)
        for mode in ('dark','light'):
            self.assertIn('animation:none!important}.ring{opacity:.15}</style>',(ROOT/f'assets/void-{mode}-still.svg').read_text())
        self.assertNotIn('{{',readme)
    def test_feed(self):
        raw=b'<rss><channel><item><title>A &amp; B</title><link>https://example.org/a</link></item><item><title>bad</title><link>javascript:alert(1)</link></item></channel></rss>'
        self.assertEqual(feed_items(raw),[{'title':'A & B','url':'https://example.org/a'}])
        raw=b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Atom</title><link href="https://example.org/b"/></entry></feed>'
        self.assertEqual(feed_items(raw),[{'title':'Atom','url':'https://example.org/b'}])
        self.assertFalse(safe_url('https://example.org/a(b)'))
        self.assertEqual(md('[x]'),r'\[x\]')
    def test_public_snapshot(self):
        data=json.loads((ROOT/'config/public-data.json').read_text())
        self.assertEqual(set(data),{'posts','repositories'})
        self.assertTrue(all(k.startswith('adenyrr/') for k in data['repositories']))

if __name__=='__main__': unittest.main()
