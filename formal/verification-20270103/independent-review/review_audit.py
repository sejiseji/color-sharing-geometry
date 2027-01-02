#!/usr/bin/env python3
"""Independent fixture-only tests: python3 review_audit.py AUDIT_SCRIPT LEAN [--output report.json]."""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("audit", type=pathlib.Path)
parser.add_argument("lean")
parser.add_argument("--output", type=pathlib.Path)
args = parser.parse_args()
audit = args.audit.resolve(strict=True)
lean_found = shutil.which(args.lean)
if not lean_found:
    raise SystemExit("Lean executable not found")
lean = str(pathlib.Path(lean_found).absolute())
version = subprocess.check_output([lean, "--version"], text=True).strip()
if "4.19.0" not in version:
    raise SystemExit("Expected Lean 4.19.0")
test_ok='import Std\ntheorem good : True := True.intro\n'
cases={
 'ordinary':({'One.lean':test_ok},['One.lean']),
 'sorry':({'One.lean':'import Std\ntheorem bad : False := by sorry\n'},['One.lean']),
 'admit':({'One.lean':'import Std\ntheorem bad : False := by admit\n'},['One.lean']),
 'custom_axiom':({'One.lean':'import Std\naxiom false_axiom : False\ntheorem bad : False := false_axiom\n'},['One.lean']),
 'custom_private_axiom_used':({'One.lean':'import Std\nprivate axiom false_axiom : False\ntheorem bad : False := false_axiom\n'},['One.lean']),
 'custom_private_axiom_unused':({'One.lean':'import Std\nprivate axiom false_axiom : False\ntheorem good : True := True.intro\n'},['One.lean']),
 'private_theorem_unused_axiom':({'One.lean':'import Std\nprivate axiom false_axiom : False\nprivate theorem bad : False := false_axiom\ntheorem good : True := True.intro\n'},['One.lean']),
 'hidden_nested_indent':({'One.lean':'import Std\nprivate axiom false_axiom : False\nnamespace Hidden\n  theorem bad : False := false_axiom\nend Hidden\ntheorem good : True := True.intro\n'},['One.lean']),
 'warning_unused_variable':({'One.lean':'import Std\ntheorem good (unused : Nat) : True := True.intro\n'},['One.lean']),
 'warning_sorry_in_private':({'One.lean':'import Std\nprivate theorem bad : False := by sorry\ntheorem good : True := True.intro\n'},['One.lean']),
 'same_namespace_named_section':({'One.lean':'import Std\nnamespace A\nsection A\ntheorem first : True := True.intro\nend A\ntheorem second : True := True.intro\nend A\n'},['One.lean']),
 'nested_dotted_namespace':({'One.lean':'import Std\nnamespace A.B\ntheorem first : True := True.intro\nend A.B\n'},['One.lean']),
 'anonymous_theorem_line':({'One.lean':'import Std\ntheorem\n  second : True := True.intro\n'},['One.lean']),
 'comment_declaration':({'One.lean':'import Std\n/- comment\ntheorem notReal : True := True.intro\n-/\ntheorem good : True := True.intro\n'},['One.lean']),
 'trailing_namespace_comment':({'One.lean':'import Std\nnamespace A -- ordinary comment\ntheorem good : True := True.intro\nend A\n'},['One.lean']),
 'duplicate_basename':({'x/One.lean':test_ok,'y/One.lean':test_ok},['x/One.lean','y/One.lean']),
 'duplicate_same_file':({'One.lean':test_ok},['One.lean','One.lean']),
 'outside_repo':({'One.lean':test_ok},['../Outside.lean']),
 'unresolved_import':({'One.lean':'import NotKnownToLeanFoo\ntheorem good : True := True.intro\n'},['One.lean']),
 'resolved_reverse_order':({'One.lean':test_ok,'Two.lean':'import One\ntheorem other : True := good\n'},['Two.lean','One.lean']),
 'cycle':({'One.lean':'import Two\n','Two.lean':'import One\n'},['Two.lean','One.lean']),
 'multiple_imports_single_line':({'One.lean':test_ok,'Two.lean':'import One\ntheorem other : True := good\n','Three.lean':'import One Two\ntheorem third : True := other\n'},['Three.lean','One.lean','Two.lean']),
 'empty_manifest':({},[]),
 'zero_theorems':({'One.lean':'import Std\ndef only := 1\n'},['One.lean']),
}
# Status/classification is retained, not absolute machine paths or raw diagnostics.
expected_pass = {"ordinary": 1, "nested_dotted_namespace": 1, "resolved_reverse_order": 2}
# The separate compiler run distinguishes unsupported audit syntax from invalid Lean.
plain_expected_fail = {"unresolved_import"}
def invoke(repo, manifest, expected=None):
    cmd = [sys.executable, str(audit), str(repo), str(manifest), lean]
    if expected is not None:
        cmd.append(str(expected))
    return subprocess.run(cmd, capture_output=True, text=True)

out = {}
for key, (files, paths) in cases.items():
    with tempfile.TemporaryDirectory(prefix="formal-audit-") as t:
        td = pathlib.Path(t)
        repo = td / "repo"
        repo.mkdir()
        (td / "Outside.lean").write_text(test_ok, encoding="utf-8")
        for name, data in files.items():
            path = repo / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(data, encoding="utf-8")
        manifest = td / "manifest.json"
        manifest.write_text(json.dumps(paths), encoding="utf-8")
        p = invoke(repo, manifest)
        ans = {"audit_accepted": p.returncode == 0}
        assert ans["audit_accepted"] == (key in expected_pass), (key, p.stdout, p.stderr)
        if p.returncode == 0:
            d = json.loads(p.stdout)
            ans["theorems"] = d["theorems"]
            assert ans["theorems"] == expected_pass[key], key
            ans["names"] = [n for proof in d["proofs"] for n in proof["axioms_by_theorem"]]
        if len(files) == 1:
            path = repo / next(iter(files))
            q = subprocess.run([lean, str(path)], cwd=repo, capture_output=True, text=True)
            ans["plain_lean_accepted"] = q.returncode == 0
            ans["plain_lean_warning"] = "warning:" in q.stdout + q.stderr
            assert ans["plain_lean_accepted"] == (key not in plain_expected_fail), key
        out[key] = ans

# Exact source/axiom/metadata results should be pinned, not just top-level totals.
with tempfile.TemporaryDirectory(prefix="formal-audit-") as t:
    td = pathlib.Path(t)
    repo = td / "repo"
    repo.mkdir()
    src = repo / "One.lean"
    src.write_text(test_ok, encoding="utf-8")
    manifest = td / "manifest.json"
    manifest.write_text(json.dumps(["One.lean"]), encoding="utf-8")
    p = invoke(repo, manifest)
    assert p.returncode == 0, p.stderr
    original = json.loads(p.stdout)
    evidence = td / "evidence.json"
    from copy import deepcopy
    def check(name, value, accept):
        evidence.write_text(json.dumps(value), encoding="utf-8")
        q = invoke(repo, manifest, evidence)
        assert (q.returncode == 0) == accept, (name, q.stdout, q.stderr)
        return {"audit_accepted": q.returncode == 0}
    out["expected_exact"] = check("expected_exact", original, True)
    mutations = {
        "expected_bad_version": lambda x: x.update(version="old version"),
        "expected_bad_file_total": lambda x: x.update(proof_files=2),
        "expected_bad_theorem_total": lambda x: x.update(theorems=2),
        "expected_bad_source_sha": lambda x: x["proofs"][0].update(sha256="0"*64),
        "expected_missing_declaration": lambda x: x["proofs"][0].update(axioms_by_theorem={}),
        "expected_bad_axioms": lambda x: x["proofs"][0]["axioms_by_theorem"].update(good=["propext"]),
        "expected_duplicate_path": lambda x: x["proofs"].append(deepcopy(x["proofs"][0])),
    }
    for name, change in mutations.items():
        bad = deepcopy(original)
        change(bad)
        out[name] = check(name, bad, False)
    evidence.write_text(json.dumps(original), encoding="utf-8")
    src.write_text(test_ok + "-- source changed, same theorem\n", encoding="utf-8")
    q = invoke(repo, manifest, evidence)
    assert q.returncode != 0, (q.stdout, q.stderr)
    out["expected_source_changed"] = {"audit_accepted": False}

report = {
    "audit_sha256": hashlib.sha256(audit.read_bytes()).hexdigest(),
    "lean_version": version,
    "source_fixture_count": len(cases),
    "evidence_fixture_count": len(out) - len(cases),
    "accepted": sum(x["audit_accepted"] for x in out.values()),
    "rejected": sum(not x["audit_accepted"] for x in out.values()),
    "cases": out,
}
result=json.dumps(report, indent=2, ensure_ascii=False) + "\n"
if args.output:
    args.output.write_text(result, encoding="utf-8")
else:
    print(result, end="")
