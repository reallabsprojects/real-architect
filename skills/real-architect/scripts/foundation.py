"""v0.2 Foundation: project scaffolding and artifact doctor."""
import json, re
from pathlib import Path


COMMANDS = {'init', 'doctor'}
ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / 'assets' / 'foundation'
ICONS = ROOT / 'assets' / 'icons'
DIRS = ['01-product', '02-brand', '03-ux', '04-design-system', '05-assets/icons', '06-prototype', '07-quality', '08-launch']
MAP = [('product-brief.json', '01-product/product-brief.json'),
       ('brand-dna.json', '02-brand/brand-dna.json'), ('decision-log.md', '02-brand/decision-log.md'), ('brand-book.md', '02-brand/brand-book.md'),
       ('state-matrix.csv', '03-ux/state-matrix.csv'),
       ('tokens.light.json', '04-design-system/tokens.light.json'), ('tokens.dark.json', '04-design-system/tokens.dark.json'),
       ('contrast-pairs.json', '04-design-system/contrast-pairs.json'), ('component-spec.md', '04-design-system/component-spec.md'),
       ('icon-manifest.json', '05-assets/icon-manifest.json'),
       ('handoff-package.md', '06-prototype/handoff-package.md'),
       ('qa-report.md', '07-quality/qa-report.md'), ('evidence.json', '07-quality/evidence.json'),
       ('launch-calendar.csv', '08-launch/launch-calendar.csv'), ('release-notes.md', '08-launch/release-notes.md')]
REQUIRED = ['01-product/product-brief.json', '02-brand/brand-dna.json', '02-brand/decision-log.md', '03-ux/state-matrix.csv',
            '04-design-system/tokens.light.json', '04-design-system/contrast-pairs.json', '05-assets/icon-manifest.json', '07-quality/qa-report.md']
PLACE = re.compile(r'\b(?:REPLACE|TBD)\b')

def register(sub):
    q = sub.add_parser('init', help='scaffold a project folder from the templates')
    q.add_argument('path', type=Path); q.add_argument('--name', default='Untitled')
    q.add_argument('--lang', default='fa', choices=['fa', 'en', 'ar']); q.add_argument('--mode', default='full', choices=['quick', 'full', 'audit', 'redesign', 'launch'])
    q = sub.add_parser('doctor', help='list which project artifacts exist, are missing, or still hold placeholders')
    q.add_argument('path', type=Path); q.add_argument('--strict', action='store_true', help='treat placeholders as failures')

def init(a):
    p = a.path
    if p.is_symlink() or (p.exists() and (not p.is_dir() or any(p.iterdir()))):
        raise ValueError(f'{p} already exists and is not an empty directory')
    for required in REQUIRED:
        source = next(src for src, dst in MAP if dst == required)
        if not (TPL / source).is_file():
            raise ValueError(f'Foundation template missing: {source}')
    for d in DIRS: (p / d).mkdir(parents=True, exist_ok=True)
    n = 0
    for src, dst in MAP:
        s = TPL / src
        if s.exists():
            text = s.read_text(encoding='utf-8')
            if s.suffix == '.json':
                def replace(obj):
                    if isinstance(obj, str): return re.sub(r'\{\{(NAME|LANG)\}\}', lambda m: {'NAME': a.name, 'LANG': a.lang}[m[1]], obj)
                    if isinstance(obj, list): return [replace(x) for x in obj]
                    if isinstance(obj, dict): return {k: replace(v) for k, v in obj.items()}
                    return obj
                text = json.dumps(replace(json.loads(text)), ensure_ascii=False, indent=2) + '\n'
            else: text = re.sub(r'\{\{(NAME|LANG)\}\}', lambda m: {'NAME': a.name, 'LANG': a.lang}[m[1]], text)
            with (p / dst).open('x', encoding='utf-8') as output: output.write(text)
            n += 1
    for f in sorted(ICONS.glob('*.svg')):
        with (p / '05-assets/icons' / f.name).open('x', encoding='utf-8') as output:
            output.write(f.read_text(encoding='utf-8'))
        n += 1
    proj = {'schema_version': 1, 'name': a.name, 'mode': a.mode, 'phase': 'strategy', 'language': a.lang,
            'direction': 'ltr' if a.lang == 'en' else 'rtl', 'approvals': [], 'notes': []}
    with (p / 'project.json').open('x', encoding='utf-8') as output:
        output.write(json.dumps(proj, ensure_ascii=False, indent=2) + '\n')
    print(f'Created {p} with {n + 1} files. Next: fill 01-product/product-brief.json, then run: doctor {p}')
    return 0

def doctor(a):
    missing = placeholders = 0
    for rel in REQUIRED:
        f = a.path / rel
        if not f.exists(): print(f'MISSING: {rel}'); missing += 1
        elif PLACE.search(f.read_text(encoding='utf-8')): print(f'PLACEHOLDER: {rel}'); placeholders += 1
        else: print(f'OK: {rel}')
    for _, rel in MAP:
        if rel not in REQUIRED and (a.path / rel).exists():
            print(f'{"PLACEHOLDER" if PLACE.search((a.path / rel).read_text(encoding="utf-8")) else "OK"} (optional): {rel}')
    print(f'Summary: {missing} missing, {placeholders} placeholder in required artifacts')
    return int(missing > 0 or (a.strict and placeholders > 0))

def run(a):
    return init(a) if a.command == 'init' else doctor(a)
