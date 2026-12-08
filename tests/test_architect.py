import sys, unittest, tempfile, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'skills/real-architect/scripts'))
import architect as a
T=ROOT/'skills/real-architect/assets/templates'
class TestArchitect(unittest.TestCase):
    def test_tokens(self): self.assertEqual(len(a.tokens(a.load(T/'tokens.json'))),10)
    def test_alias(self): self.assertEqual(a.tokens({'a':{'$type':'number','$value':1},'b':{'$value':'{a}'}})['b'],('number',1))
    def test_cycle(self):
        with self.assertRaises(ValueError): a.tokens({'a':{'$value':'{b}'},'b':{'$value':'{a}'}})
    def test_missing_alias(self):
        with self.assertRaises(ValueError): a.tokens({'a':{'$value':'{b}'}})
    def test_type_mismatch(self):
        with self.assertRaises(ValueError): a.tokens({'a':{'$type':'number','$value':1},'b':{'$type':'color','$value':'{a}'}})
    def test_invalid_color(self):
        with self.assertRaises(ValueError): a.tokens({'a':{'$type':'color','$value':{'colorSpace':'srgb','components':[1,2,0]}}})
    def test_contrast(self): self.assertTrue(all(x[-1] for x in a.contrast(a.tokens(a.load(T/'tokens.json')),a.load(T/'contrast-pairs.json'))))
    def test_contrast_fail(self): self.assertFalse(a.contrast(a.tokens(a.load(T/'tokens.json')),[{'foreground':'color.text','background':'color.text','minimum':4.5}])[0][-1])
    def test_css(self): self.assertIn('--color-primary: #4f82ff;',a.css(a.tokens(a.load(T/'tokens.json'))))
    def test_dna(self): self.assertEqual(a.dna(a.load(T/'brand-dna.json'))['name'],'RealArchitect')
    def test_compare(self):
        x=a.load(T/'brand-dna.json'); y=a.load(T/'brand-dna.json'); y['locked']['primary']='#ffffff'; self.assertEqual(a.compare(x,y),['primary'])
    def test_icons(self):
        paths=list((ROOT/'examples/fieldnote/icons').glob('*.svg')); self.assertGreaterEqual(len(paths),6)
        for p in paths: self.assertTrue(a.svg(p))
    def test_svg_reject_script(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.svg'; p.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><script/></svg>')
            with self.assertRaises(ValueError): a.svg(p)
    def test_duplicate_json(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.json'; p.write_text('{"a":1,"a":2}')
            with self.assertRaises(ValueError): a.load(p)
    def test_css_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.css'; p.write_text('keep'); self.assertEqual(a.main(['css',str(T/'tokens.json'),str(p)]),1); self.assertEqual(p.read_text(),'keep')
    def test_skill(self): self.assertEqual(a.main(['skill',str(ROOT/'skills/real-architect/SKILL.md')]),0)
