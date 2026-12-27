#!/usr/bin/env python3
"""Dependency-free checks for RealArchitect's documented, deliberately restricted formats."""
import argparse, json, math, re, sys, xml.etree.ElementTree as ET
from pathlib import Path
import foundation

def require(ok, message):
    if not ok: raise ValueError(message)

def load(p):
    def pairs(xs):
        d={}
        for k,v in xs:
            require(k not in d, f'duplicate key: {k}'); d[k]=v
        return d
    def finite_float(value):
        result = float(value)
        require(math.isfinite(result), 'nonfinite JSON number')
        return result
    return json.loads(Path(p).read_text(encoding='utf-8'), object_pairs_hook=pairs,
                      parse_float=finite_float,
                      parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))

def number(x):
    if type(x) not in (int,float): return False
    try: return math.isfinite(x)
    except OverflowError: return False

def tokens(doc):
    require(isinstance(doc,dict),'token root must be object'); flat={}
    def walk(node, path, inherited=None):
        require(isinstance(node,dict),f'{path}: expected object')
        typ=node.get('$type',inherited)
        if '$type' in node:
            require(isinstance(typ, str) and typ in ('color','dimension','fontFamily','number'),
                    f'{path}: unsupported token type {typ}')
        if '$description' in node:
            require(isinstance(node['$description'], str), f'{path}: description must be string')
        if '$extensions' in node:
            require(isinstance(node['$extensions'], dict), f'{path}: extensions must be object')
        if '$value' in node:
            require(path and not any(not k.startswith('$') for k in node),f'{path}: mixed group/token')
            for k in node:
                require(k in ('$type','$value','$description','$extensions'),
                        f'{path}: unsupported token metadata {k}')
            flat[path]=(typ,node['$value']); return
        for k,v in node.items():
            if k.startswith('$'):
                require(k in ('$type','$description','$extensions'), f'{path}: unsupported group metadata {k}'); continue
            require(re.fullmatch(r'[a-zA-Z0-9_-]+',k),f'invalid token key: {k}')
            walk(v, f'{path}.{k}' if path else k,typ)
    walk(doc,''); require(flat,'no tokens')
    resolved={}
    def resolve(k,seen):
        require(k in flat,f'missing alias target {k}'); require(k not in seen,f'alias cycle {k}')
        if k in resolved: return resolved[k]
        t,v=flat[k]
        if isinstance(v,str) and re.fullmatch(r'\{[^{}]+\}',v):
            tt,v=resolve(v[1:-1],seen|{k}); require(t is None or t==tt,f'{k}: alias type mismatch'); t=tt
        if t=='color':
            require(isinstance(v,dict) and v.get('colorSpace')=='srgb',f'{k}: only sRGB supported')
            c=v.get('components'); a=v.get('alpha',1)
            require(isinstance(c,list) and len(c)==3 and all(number(n) and 0<=n<=1 for n in c) and number(a) and 0<=a<=1,f'{k}: invalid color')
        elif t=='dimension':
            require(isinstance(v,dict) and number(v.get('value')) and v.get('unit') in ('px','rem'),f'{k}: invalid dimension')
        elif t=='fontFamily':
            require(isinstance(v,(str,list)) and bool(v) and all(isinstance(s,str) and re.fullmatch(r'[\w -]+',s) for s in ([v] if isinstance(v,str) else v)),f'{k}: invalid font family')
        elif t=='number': require(number(v),f'{k}: invalid number')
        else: raise ValueError(f'{k}: unsupported token type {t}')
        resolved[k]=(t,v); return t,v
    for k in flat: resolve(k,set())
    return resolved

def luminance(v):
    require(v.get('alpha',1)==1,'contrast requires opaque colors')
    return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,w in zip(v['components'],(.2126,.7152,.0722)))

def rgb8(v):
    # The CSS export serializes sRGB components as integer 0..255 channels.
    return tuple(round(x * 255) for x in v['components'])

def displayed_luminance(v):
    require(v.get('alpha',1)==1,'contrast requires opaque colors')
    return luminance({'components': [x / 255 for x in rgb8(v)]})

def contrast(t,pairs):
    require(isinstance(pairs,list) and pairs,'contrast pairs required'); result=[]
    for i,p in enumerate(pairs,1):
        prefix=f'contrast pair #{i}'
        require(isinstance(p,dict),f'{prefix}: expected an object')
        a,b=p.get('foreground'),p.get('background'); m=p.get('minimum')
        require(isinstance(a,str) and isinstance(b,str) and bool(a) and bool(b),f'{prefix}: foreground and background must be token names')
        require(type(m) in (int,float) and 1<=m<=21,f'{prefix}: minimum must be a number from 1 to 21')
        require(a in t and b in t and t[a][0]==t[b][0]=='color',f'{prefix}: {a!r} and {b!r} must reference color tokens')
        x,y=sorted((displayed_luminance(t[a][1]),displayed_luminance(t[b][1]))); ratio=(y+.05)/(x+.05)
        result.append((a,b,ratio,m,ratio>=m))
    return result

def contrast_line(a,b,ratio,minimum,ok):
    shown=f'{ratio:.2f}'
    if (float(shown)>=minimum)!=ok: shown=repr(ratio)
    return f'{"PASS" if ok else "FAIL"}: {a} / {b}: {shown}:1 (min {minimum})'

def css(t):
    out=[':root {']; names=set()
    for k,(typ,v) in sorted(t.items()):
        name=k.replace('.','-'); require(name not in names,f'CSS name collision {name}'); names.add(name)
        if typ=='color':
            r,g,b=rgb8(v); a=v.get('alpha',1); val=f'rgba({r}, {g}, {b}, {a})' if a!=1 else f'#{r:02x}{g:02x}{b:02x}'
        elif typ=='dimension': val=f"{v['value']}{v['unit']}"
        elif typ=='fontFamily':
            families=[v] if isinstance(v,str) else v
            generic={'serif','sans-serif','monospace','cursive','fantasy','system-ui',
                     'ui-serif','ui-sans-serif','ui-monospace','ui-rounded','math',
                     'emoji','fangsong'}
            val=', '.join(s if s.lower() in generic else f'"{s}"' for s in families)
        else: val=str(v)
        out.append(f'  --{name}: {val};')
    return '\n'.join(out+['}'])+'\n'

def svg(path):
    raw=Path(path).read_text(encoding='utf-8'); require(len(raw)<100000 and not re.search(r'<!DOCTYPE|<!ENTITY',raw,re.I),'unsafe SVG declaration or size')
    root=ET.fromstring(raw); ns='{http://www.w3.org/2000/svg}'; require(root.tag==ns+'svg' and root.get('viewBox')=='0 0 24 24','expected SVG 24x24 viewBox')
    require(root.get('fill')=='none' and root.get('stroke')=='currentColor' and root.get('stroke-width')=='2' and root.get('stroke-linecap')=='round' and root.get('stroke-linejoin')=='round','inconsistent icon stroke')
    allowed={'svg','path','circle','rect','line','polyline','polygon','ellipse','g','title','desc'}
    attrs={'viewBox','fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','d','cx','cy','r','rx','ry','x','y','width','height','x1','y1','x2','y2','points','role','aria-hidden','aria-label'}
    for e in root.iter():
        require(e.tag.startswith(ns) and e.tag[len(ns):] in allowed,f'unsupported element {e.tag}')
        for k,v in e.attrib.items():
            require(k in attrs and not re.search(r'url\s*\(|javascript:',v,re.I),f'unsupported attribute {k}')
            if k=='stroke': require(v=='currentColor','stroke override')
            if k=='fill': require(v=='none','fill override')
            if k=='stroke-width': require(v=='2','stroke width override')
            if k=='stroke-linecap': require(v=='round','stroke linecap override')
            if k=='stroke-linejoin': require(v=='round','stroke linejoin override')
    return True

def dna(d):
    require(isinstance(d,dict) and type(d.get('schema_version')) is int and d['schema_version']==1,'unsupported DNA schema')
    for k in ('name','version','status','promise'): require(isinstance(d.get(k),str) and d[k].strip(),f'missing {k}')
    require(isinstance(d.get('locked'),dict) and isinstance(d.get('tone'),dict) and isinstance(d.get('personality'),list) and isinstance(d.get('decision_log'),list),'invalid DNA structure')
    return d

def json_equal(a,b):
    # JSON booleans and numbers are distinct even though Python True == 1.
    # Preserve JSON number semantics: 1 and 1.0 are equivalent.
    if type(a) in (int,float) and type(b) in (int,float):
        return a == b
    if type(a) is not type(b):
        return False
    if isinstance(a,dict):
        return a.keys() == b.keys() and all(json_equal(v,b[k]) for k,v in a.items())
    if isinstance(a,list):
        return len(a) == len(b) and all(json_equal(x,y) for x,y in zip(a,b))
    return a == b

def compare(old,new):
    dna(old); dna(new)
    return [k for k,v in old['locked'].items() if k not in new['locked'] or not json_equal(v,new['locked'][k])]

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='command',required=True)
    for name in ('tokens','icons','dna','skill'):
        q=sub.add_parser(name); q.add_argument('path',type=Path)
    q=sub.add_parser('contrast'); q.add_argument('path',type=Path); q.add_argument('pairs',type=Path); q.add_argument('--json',action='store_true',help='emit contrast results as structured JSON')
    q=sub.add_parser('css'); q.add_argument('path',type=Path); q.add_argument('output',type=Path)
    q=sub.add_parser('compare'); q.add_argument('old',type=Path); q.add_argument('new',type=Path)
    import systems
    foundation.register(sub)
    systems.register(sub)
    a=p.parse_args(argv)
    try:
        if a.command in systems.COMMANDS: return systems.run(a)
        if a.command in foundation.COMMANDS: return foundation.run(a)
        if a.command=='tokens': print(f'PASS: {len(tokens(load(a.path)))} tokens')
        elif a.command=='contrast':
            rs=contrast(tokens(load(a.path)),load(a.pairs))
            if a.json:
                rows=[dict(foreground=f, background=b, ratio=r, minimum=m, passed=ok)
                      for f,b,r,m,ok in rs]
                print(json.dumps({'schema_version':1,'passed':all(r[-1] for r in rs),
                                  'pairs':rows},allow_nan=False))
            else:
                for row in rs: print(contrast_line(*row))
            return int(not all(r[-1] for r in rs))
        elif a.command=='css':
            content=css(tokens(load(a.path)))
            with a.output.open('x',encoding='utf-8') as f: f.write(content)
            print(f'Wrote {a.output}')
        elif a.command=='icons':
            files=sorted(a.path.glob('*.svg')) if a.path.is_dir() else [a.path]; require(files,'no SVG files')
            for f in files: svg(f)
            print(f'PASS: {len(files)} icons (restricted structure; not visual or security certification)')
        elif a.command=='dna': dna(load(a.path)); print('PASS: DNA structure')
        elif a.command=='compare':
            changes=compare(load(a.old),load(a.new)); print('Locked changes: '+(', '.join(changes) or 'none')); return int(bool(changes))
        elif a.command=='skill':
            s=a.path.read_text(encoding='utf-8'); m=re.match(r'\A---\n(.*?)\n---\n',s,re.S); require(m,'missing YAML delimiters')
            n=re.search(r'^name: ([a-z0-9]+(?:-[a-z0-9]+)*)$',m[1],re.M); d=re.search(r'^description: (.+)$',m[1],re.M)
            require(n and len(n[1])<=64 and n[1]==a.path.absolute().parent.name,'invalid name'); require(d and 1<=len(d[1])<=1024,'invalid description')
            require(len(s.splitlines())<=500,'skill exceeds local line budget'); print('PASS: local frontmatter/layout check (not full YAML validation)')
        return 0
    except (ValueError,TypeError,KeyError,OSError,ET.ParseError,AttributeError,RecursionError) as e: print(f'FAIL: {e}',file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
