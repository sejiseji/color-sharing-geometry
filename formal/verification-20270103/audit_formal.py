#!/usr/bin/env python3
"""Audit a curated finite proof list, with no modification to repository sources.
Usage: python3 audit_formal.py /path/to/repo /path/to/proofs.json [lean executable] [expected-results.json]
Manifest is a JSON list of repository-relative Lean source paths.
Only the curated supported source syntax is counted. This is not a Lean parser or an arbitrary-code security scanner; do not use on untrusted files."""
from pathlib import Path
import json,subprocess,tempfile,sys,os,re,hashlib
repo=Path(sys.argv[1]).resolve()
paths=json.loads(Path(sys.argv[2]).read_text())
if not isinstance(paths,list) or not paths or any(not isinstance(x,str) for x in paths) or len(paths)!=len(set(paths)):
    raise ValueError('Expected nonempty unique proof path list')
lean=sys.argv[3] if len(sys.argv)>3 else 'lean'
version=subprocess.check_output([lean,'--version'],text=True).strip()
if '4.19.0' not in version: raise SystemExit('Expected Lean 4.19.0')
allowed={'propext','Quot.sound','Classical.choice'}
def theorem_names(s):
    ns=[];names=[]
    for line in s.splitlines():
        m=re.match(r'^namespace\s+([\w.]+)\s*$',line)
        if m:ns.append(m.group(1));continue
        if re.match(r'^\s*(namespace|section)\b',line):raise ValueError('Unsupported namespace/section format')
        m=re.match(r'^end\s+([\w.]+)\s*$',line)
        if m and ns and m.group(1)==ns[-1]:ns.pop();continue
        if re.match(r'^\s*end(?:\s|$)',line):raise ValueError('Unsupported end/namespace nesting')
        m=re.match(r"^theorem[ \t]+([\w.']+)",line)
        if m:names.append('.'.join(ns+[m.group(1)]));continue
        if re.match(r'^\s*(?:@\[[^]]+\]\s*)?(?:(?:private|protected|noncomputable|unsafe|partial)\s+)*(?:theorem|lemma)\b',line):
            raise ValueError('Unsupported theorem declaration form')
    if ns or not names:raise ValueError('Unclosed namespace or no explicit theorem declarations')
    return names
def run(cmd,root,env):
    p=subprocess.run(cmd,cwd=root,env=env,text=True,capture_output=True)
    out=p.stdout+p.stderr
    if p.returncode or re.search(r'sorryAx|\bwarning:|\berror:',out):raise AssertionError(out)
    return out
with tempfile.TemporaryDirectory() as td:
    root=Path(td);env=os.environ.copy();env['LEAN_PATH']=str(root)
    src={}
    for rel in paths:
        file=(repo/rel).resolve()
        if repo not in file.parents:raise ValueError('Outside repository')
        s=file.read_text()
        if re.search(r'^\s*(?:@\[[^]]+\]\s*)?(?:(?:private|protected|noncomputable|unsafe|partial)\s+)*(?:axiom|admit|sorry)\b',s,re.M):raise ValueError('Proof placeholder or new axiom line: '+rel)
        if file.stem in src:raise ValueError('Duplicate module basename: '+rel)
        src[file.stem]=(rel,s,hashlib.sha256(file.read_bytes()).hexdigest())
        (root/file.name).write_text(s)
    done=set();results=[]
    while len(done)<len(src):
        progressed=False
        for stem,(rel,s,source_hash) in src.items():
            if stem in done:continue
            deps={m for m in re.findall(r'^import\s+([\w.]+)',s,re.M) if m in src}
            if not deps<=done:continue
            out=run([lean,'-o',stem+'.olean',stem+'.lean'],root,env)
            names=theorem_names(s)
            # Separate module imports the proof file and prints all explicit
            # declarations; no source edits, extra axioms or native decisions.
            audit='import '+stem+'\n'+'\n'.join('#print axioms '+n for n in names)+'\n'
            (root/'FullAudit.lean').write_text(audit)
            output=run([lean,'FullAudit.lean'],root,env)
            findings={}
            for ln in output.splitlines():
                m=re.fullmatch(r"'([^']+)' depends on axioms: \[(.*)\]",ln)
                if m:
                    vals=[x.strip() for x in m.group(2).split(',') if x.strip()]
                    if not set(vals)<=allowed:raise AssertionError(ln)
                    findings[m.group(1)]=vals
                m=re.fullmatch(r"'([^']+)' does not depend on any axioms",ln)
                if m:findings[m.group(1)]=[]
            if set(names)!=set(findings):raise AssertionError((rel,set(names)-set(findings),output[:250]))
            results.append(dict(path=rel,sha256=source_hash,theorems=len(names),axioms_by_theorem=findings))
            done.add(stem);progressed=True
        if not progressed:raise AssertionError('Unresolved module dependencies')
report=dict(version=version,proof_files=len(results),theorems=sum(x['theorems'] for x in results),proofs=results)
if len(sys.argv)>4:
    expected=json.loads(Path(sys.argv[4]).read_text())
    if ('4.19.0' not in expected.get('version','') or expected.get('proof_files')!=report['proof_files'] or expected.get('theorems')!=report['theorems'] or
        len(expected.get('proofs',[]))!=expected['proof_files'] or len({p['path'] for p in expected['proofs']})!=expected['proof_files']):
        raise ValueError('Recorded audit metadata does not match curated proof set')
    def canonical(r):
        return {p['path']:(p['sha256'],p['theorems'],{n:sorted(a) for n,a in p['axioms_by_theorem'].items()}) for p in r['proofs']}
    if canonical(expected)!=canonical(report):raise AssertionError('Proof source hashes or declaration/axiom audit differ from recorded evidence')
print(json.dumps(report,indent=2,ensure_ascii=False))
