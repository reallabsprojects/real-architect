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

class TestSystems(unittest.TestCase):
    CLI = TestFoundation.CLI
    cli = TestFoundation.cli
    def test_book_fa_and_en_and_preserve_existing(self):
        t=T.parent/'foundation'
        d=self.CLI.parent.parent/'examples/sabz-market/02-brand/brand-dna.json'
        with tempfile.TemporaryDirectory() as loc:
            fa=Path(loc)/'fa.html'; en=Path(loc)/'en.html'
            for lang,path,direction in [('fa',fa,'rtl'),('en',en,'ltr')]:
                result=self.cli('brandbook',d,t/'tokens.light.json',path,'--lang',lang)
                self.assertEqual(result.returncode,0,result.stderr)
                html=path.read_text(encoding='utf-8')
                self.assertIn(f'<html lang="{lang}" dir="{direction}">',html)
                self.assertIn('Sabz Market',html)
            self.assertIn('شخصیت برند',fa.read_text(encoding='utf-8'))
            before=fa.read_bytes()
            self.assertEqual(self.cli('brandbook',d,t/'tokens.light.json',fa).returncode,1)
            self.assertEqual(fa.read_bytes(),before)
    def test_book_localizes_navigation_metadata_and_unambiguous_decision_states(self):
        t=T.parent/'foundation'
        with tempfile.TemporaryDirectory() as loc:
            p=Path(loc)/'dna.json'
            d=a.load(T/'brand-dna.json')
            d['status']='candidate'
            d['decision_log']=[{'decision':'literal marker Date','approved':'false'},
                               {'decision':'Owner approved','approved':True}]
            p.write_text(json.dumps(d),encoding='utf-8')
            for lang,book,state,pending,approved,foot in (
                ('fa','راهنمای هویت برند','وضعیت','در انتظار تأیید','تأییدشده','این سند ادعای حقوقی'),
                ('en','Brand book','State','pending','approved','This page makes no legal'),
            ):
                out=Path(loc)/f'{lang}.html'
                r=self.cli('brandbook',p,t/'tokens.light.json',out,'--lang',lang)
                self.assertEqual(r.returncode,0,r.stderr)
                h=out.read_text(encoding='utf-8')
                for fragment in (f'· {book}</title>',f'scope="col">{state}',foot,
                                 f'literal marker Date</td><td>{pending}',
                                 f'Owner approved</td><td>{approved}'):
                    self.assertIn(fragment,h)
                self.assertIn('<bdi dir="ltr">v',h)
                if lang=='fa':
                    self.assertNotIn('Generated by RealArchitect',h)
                    self.assertIn('<bdi>پیشنهادی</bdi>',h)
    def test_book_swatch_labels_are_readable_for_quantized_srgb(self):
        import re

        def luminance(rgb):
            linear = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
                      for v in (c / 255 for c in rgb))
            return sum(c * w for c, w in zip(linear, (.2126, .7152, .0722)))

        # All grays plus selected saturated and fractional colors, spanning the
        # black/white contrast crossover. Include a translucent token as a control.
        swatches = {f'gray{i}': [i / 255] * 3 for i in range(256)}
        swatches.update(red=[1, 0, 0], green=[0, 1, 0], blue=[0, 0, 1],
                        fractional=[.126, .551, .637])
        entries = {k: {'$value': {'colorSpace': 'srgb', 'components': v}}
                   for k, v in swatches.items()}
        entries['translucent'] = {'$value': {'colorSpace': 'srgb',
                                            'components': [.7, .7, .7], 'alpha': .5}}
        with tempfile.TemporaryDirectory() as loc:
            data = Path(loc) / 'tokens.json'
            out = Path(loc) / 'book.html'
            data.write_text(json.dumps({'color': {'$type': 'color', **entries}}), encoding='utf-8')
            for lang in ('fa', 'en'):
                result = self.cli('brandbook', T/'brand-dna.json', data, out, '--lang', lang, '--force')
                self.assertEqual(result.returncode, 0, result.stderr)
                colors = re.findall(r'background:(#[0-9a-f]{6});color:(#[0-9a-f]{6})"><strong>color\.([^<]+)', out.read_text(encoding='utf-8'))
                self.assertEqual({name for _, _, name in colors}, set(swatches))
                for bg, fg, name in colors:
                    b = luminance(bytes.fromhex(bg[1:]))
                    f = luminance(bytes.fromhex(fg[1:]))
                    actual = (max(b, f) + .05) / (min(b, f) + .05)
                    self.assertGreaterEqual(actual, 4.5, (lang, name, bg, fg, actual))
                    self.assertAlmostEqual(actual, max((b + .05) / .05, 1.05 / (b + .05)))

    def test_book_keeps_literal_placeholders_and_escapes_text(self):
        t=T.parent/'foundation'
        with tempfile.TemporaryDirectory() as loc:
            p=Path(loc)/'dna.json'
            dna=a.load(T/'brand-dna.json'); dna['name']='<Sample> __BODY__'; p.write_text(json.dumps(dna),encoding='utf-8')
            out=Path(loc)/'book.html'
            self.assertEqual(self.cli('brandbook',p,t/'tokens.light.json',out).returncode,0)
            s=out.read_text(encoding='utf-8')
            self.assertIn('&lt;Sample&gt; __BODY__',s)
            self.assertNotIn('<Sample>',s)
    def test_manifest_and_duplicate_file(self):
        t=T.parent/'foundation'; icons=T.parent/'icons'
        self.assertIn('8 icons',self.cli('manifest',t/'icon-manifest.json',icons).stdout)
        with tempfile.TemporaryDirectory() as loc:
            m=a.load(t/'icon-manifest.json')
            m['icons'][1]['file']=m['icons'][0]['file']
            p=Path(loc)/'manifest.json'; p.write_text(json.dumps(m),encoding='utf-8')
            o=self.cli('manifest',p,icons)
            self.assertEqual(o.returncode,1)
            self.assertIn('duplicate icon file',o.stderr)
    def test_rtl_pattern_ignores_zero_reports_actual_values(self):
        with tempfile.TemporaryDirectory() as loc:
            p=Path(loc)/'style.css'
            p.write_text('a { letter-spacing: 0px; margin-inline-start: 4px; }',encoding='utf-8')
            self.assertEqual(self.cli('rtl-lint',p).returncode,0)
            p.write_text('a { letter-spacing: 0.1em; margin-left: 4px; }',encoding='utf-8')
            o=self.cli('rtl-lint',p)
            self.assertEqual(o.returncode,1)
            self.assertIn('2 issues',o.stdout)
            self.assertEqual(self.cli('rtl-lint',p,'--warn-only').returncode,0)

class TestRenderedCSS(unittest.TestCase):
    CLI = TestFoundation.CLI
    cli = TestFoundation.cli

    def test_contrast_uses_same_rgb_as_generated_css(self):
        # A raw ratio can pass while the rounded 8-bit CSS pair fails.
        def color(x):
            return {'$type': 'color', '$value': {'colorSpace': 'srgb', 'components': [x]*3}}
        with tempfile.TemporaryDirectory() as loc:
            p = Path(loc)
            (p/'tokens.json').write_text(json.dumps({'color': {'gray': color(118.6/255), 'white': color(1)}}))
            (p/'pairs.json').write_text(json.dumps([{'foreground':'color.gray','background':'color.white','minimum':4.5}]))
            r = self.cli('css',p/'tokens.json',p/'style.css')
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertIn('--color-gray: #777777;', (p/'style.css').read_text())
            x = self.cli('contrast',p/'tokens.json',p/'pairs.json','--json')
            self.assertEqual(x.returncode,1,x.stderr)
            data = json.loads(x.stdout)
            self.assertFalse(data['passed'])
            linear = ((119/255 + .055)/1.055)**2.4
            self.assertAlmostEqual(data['pairs'][0]['ratio'], 1.05/(linear+.05))
            self.assertLess(data['pairs'][0]['ratio'],4.5)

    def test_rtl_keywords_are_case_insensitive(self):
        with tempfile.TemporaryDirectory() as loc:
            p=Path(loc)/'style.CSS'
            p.write_text('a { MARGIN-LEFT: 4px; TEXT-ALIGN: RIGHT; LETTER-SPACING: NORMAL; }')
            x=self.cli('rtl-lint',p)
            self.assertEqual(x.returncode,1,x.stderr)
            self.assertIn('2 issues',x.stdout)

    def test_rtl_lint_never_reads_linked_files(self):
        with tempfile.TemporaryDirectory() as loc:
            root=Path(loc); project=root/'project'; project.mkdir()
            outside=root/'other.css'; outside.write_text('a { margin-left: 9px; }')
            (project/'local.css').write_text('a { margin-inline-start: 4px; }')
            link=project/'external.css'
            try: link.symlink_to(outside)
            except (OSError, NotImplementedError): self.skipTest('symbolic links not permitted')
            r=self.cli('rtl-lint',project)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertIn('1 files',r.stdout)
            self.assertNotIn('external.css',r.stdout)
            direct=self.cli('rtl-lint',link)
            self.assertEqual(direct.returncode,1)
            self.assertIn('symbolic-link',direct.stderr)
