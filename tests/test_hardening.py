"""Regression checks for the documented token and locked-DNA subset."""
import copy,json,sys,tempfile,unittest,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/real-architect/scripts'))
import architect as a
T=ROOT/'skills/real-architect/assets/templates'
CLI=ROOT/'skills/real-architect/scripts/architect.py'
class TestPrivateHardening(unittest.TestCase):
    def test_locked_nested_boolean_number_distinction(self):
        old=a.load(T/'brand-dna.json')
        old['locked']['fixture']={'enabled':True,'children':[False,{'count':1}]}
        new=copy.deepcopy(old)
        new['locked']['fixture']['enabled']=1
        new['locked']['fixture']['children'][0]=0
        self.assertEqual(a.compare(old,new),['fixture'])
        new=copy.deepcopy(old);new['locked']['fixture']['children'][1]['count']=1.0
        self.assertEqual(a.compare(old,new),[])
        del new['locked']['fixture']
        self.assertEqual(a.compare(old,new),['fixture'])
    def test_locked_change_cli_exit_and_name(self):
        old=a.load(T/'brand-dna.json');old['locked']['fixture']=[True]
        new=copy.deepcopy(old);new['locked']['fixture']=[1]
        with tempfile.TemporaryDirectory() as d:
            old_path=Path(d)/'old.json'; new_path=Path(d)/'new.json'
            old_path.write_text(json.dumps(old));new_path.write_text(json.dumps(new))
            r=subprocess.run([sys.executable,str(CLI),'compare',str(old_path),str(new_path)],capture_output=True,text=True)
            self.assertEqual(r.returncode,1)
            self.assertIn('Locked changes: fixture',r.stdout)
    def test_schema_version_not_boolean_or_float(self):
        d=a.load(T/'brand-dna.json')
        for bad in (True,False,1.0,'1',2):
            d['schema_version']=bad
            with self.subTest(version=bad), self.assertRaises(ValueError):a.dna(d)
    def test_leaf_metadata_malformed(self):
        for extra in ({'$unsupported':True},{'$type':None},{'$type':[]},{'$description':{}},{'$extensions':[]},{'$type':'unsupported'}):
            with self.subTest(extra=extra),self.assertRaises(ValueError):
                a.tokens({'a':{'$type':'number','$value':1,**extra}})
        self.assertEqual(a.tokens({'a':{'$type':'number','$value':1,'$description':'Example','$extensions':{}}})['a'],('number',1))
        self.assertEqual(a.tokens({'$type':'number','a':{'$value':1},'b':{'$value':'{a}'}})['b'],('number',1))
    def test_nonfinite_json_float_overflow(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.json'
            for v in ('1e309','-1e309','NaN','Infinity'):
                p.write_text('{"number":'+v+'}')
                with self.subTest(value=v),self.assertRaises(ValueError):a.load(p)
            p.write_text('{"number":1e308}');self.assertEqual(a.load(p)['number'],1e308)
    def test_icon_child_round_stroke(self):
        head='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.svg'
            for attr in ('stroke-linecap="square"','stroke-linejoin="miter"'):
                p.write_text(head+'<path d="M1 1L12 12" '+attr+'/></svg>')
                with self.subTest(attr=attr),self.assertRaises(ValueError):a.svg(p)
            p.write_text(head+'<path d="M1 1L12 12" stroke-linejoin="round"/></svg>');self.assertTrue(a.svg(p))
    def test_css_collision_still_rejected(self):
        t=a.tokens({'a-b':{'$type':'number','$value':1},'a':{'b':{'$type':'number','$value':2}}})
        with self.assertRaises(ValueError):a.css(t)
if __name__=='__main__':unittest.main()
