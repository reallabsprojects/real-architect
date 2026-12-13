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

class TestFoundation(unittest.TestCase):
    CLI = ROOT/'skills/real-architect/scripts/architect.py'
    def cli(self,*args):
        import subprocess
        return subprocess.run([sys.executable,str(self.CLI),*map(str,args)],capture_output=True,text=True)
    def test_init_persian_project_and_exits(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'project'
            name='ایده "نقل" \\ مسیر\n{{LANG}}'
            self.assertEqual(self.cli('init',p,'--name',name,'--lang','fa','--mode','audit').returncode,0)
            project=json.loads((p/'project.json').read_text(encoding='utf-8'))
            self.assertEqual((project['name'], project['mode'],project['direction']),(name,'audit','rtl'))
            self.assertEqual(a.load(p/'02-brand/brand-dna.json')['name'],name)
            self.assertEqual(len(list((p/'05-assets/icons').glob('*.svg'))),8)
            self.assertEqual(self.cli('doctor',p).returncode,0)
            self.assertEqual(self.cli('doctor',p,'--strict').returncode,1)
            before=(p/'project.json').read_bytes()
            self.assertEqual(self.cli('init',p,'--name','Do not write').returncode,1)
            self.assertEqual((p/'project.json').read_bytes(),before)
    def test_init_accepts_existing_empty_directory(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            self.assertEqual(self.cli('init',p,'--lang','en').returncode,0)
            self.assertEqual(a.load(p/'project.json')['direction'],'ltr')
    def test_doctor_example_and_empty(self):
        self.assertEqual(self.cli('doctor',self.CLI.parent.parent/'examples/sabz-market','--strict').returncode,0)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.cli('doctor',d).returncode,1)
    def test_foundation_light_dark_contrast_and_beta4_json(self):
        t=T.parent/'foundation'
        for mode in ('light','dark'):
            res=self.cli('contrast',t/f'tokens.{mode}.json',t/'contrast-pairs.json','--json')
            self.assertEqual(res.returncode,0,res.stderr)
            data=json.loads(res.stdout)
            self.assertEqual(data['schema_version'],1)
            self.assertTrue(data['passed'])
            self.assertEqual(len(data['pairs']),5)
