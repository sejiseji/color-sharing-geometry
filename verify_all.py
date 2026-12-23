"""Reproduce all checked-in numeric results and Lean files in an isolated copy.

Use --sources to verify the measured-reflectance experiment, or --download to
retrieve the three hash-pinned upstream inputs in a temporary directory.
A skipped benchmark is reported explicitly. Source files are never executed.
"""
import argparse, json, math, os, pathlib, shutil, subprocess, sys, tempfile
from benchmark_summary import summarize_benchmark
ROOT=pathlib.Path(__file__).resolve().parent
JSON_TESTS={
 "verify_complex_comparison.py":"complex_comparison.json",
 "verify_complex_optimization.py":"complex_optimization.json",
 "verify_complex_bounds.py":"complex_bounds.json",
 "verify_complex_operations.py":"complex_operations.json",
 "verify_complex_phase.py":"complex_phase.json",
 "verify_complex_base.py":"complex_base.json",
 "verify_3d.py":"foundations_3d.json",
 "verify_response.py":"response.json",
 "verify_color_spaces.py":"color_spaces.json",
 "verify_operations.py":"operations.json",
 "verify_restriction.py":"restriction.json",
 "verify_partial_sync.py":"partial_sync.json",
 "verify_laws.py":"laws.json",
 "verify_approximation.py":"approximation.json",
 "verify_optimization.py":"optimization.json",
 "verify_multifactor.py":"multifactor.json",
 "verify_optimization_independent.py":"optimization_independent.json",
 "verify_partial_sync_independent.py":"partial_sync_independent.json",
 "verify_response_profile.py":"response_profile.json"}

def check_eq(a,b,where):
    if isinstance(a,bool) or isinstance(b,bool):
        if not (isinstance(a,bool) and isinstance(b,bool) and a==b):raise AssertionError(f"{where}: {a!r} != {b!r}")
    elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
        if isinstance(a,int) and isinstance(b,int):
            if a!=b: raise AssertionError(f"{where}: {a} != {b}")
        elif not (math.isfinite(a) and math.isfinite(b) and math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-10)):
            raise AssertionError(f"{where}: {a} != {b}")
    elif isinstance(a,dict) and isinstance(b,dict):
        if a.keys()!=b.keys():raise AssertionError(f"{where}: keys differ")
        for k in a:check_eq(a[k],b[k],f"{where}.{k}")
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b):raise AssertionError(f"{where}: length differs")
        for i,(x,y) in enumerate(zip(a,b)):check_eq(x,y,f"{where}[{i}]")
    elif type(a)!=type(b) or a!=b:
        raise AssertionError(f"{where}: {a!r} != {b!r}")

def compare(actual,filename):
    expected=json.loads((ROOT/"results"/filename).read_text())
    check_eq(actual,expected,filename)
    print(f"PASS {filename}")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--lean",default="lean",help="Lean 4.19.0 executable")
    p.add_argument("--sources",type=pathlib.Path)
    p.add_argument("--download",action="store_true")
    args=p.parse_args()
    if sys.flags.optimize:raise SystemExit("Run without -O: repository test scripts use assert.")
    env=os.environ.copy();env.pop("PYTHONOPTIMIZE",None)
    with tempfile.TemporaryDirectory(prefix="csg-verify-") as d:
        stage=pathlib.Path(d)/"repo"
        shutil.copytree(ROOT,stage,ignore=shutil.ignore_patterns(".git","__pycache__",".DS_Store","*.olean","*.ilean"))
        def run(*cmd):
            out=subprocess.run(cmd,cwd=stage,env=env,text=True,capture_output=True)
            if out.returncode:raise RuntimeError(f"{cmd[0:2]}\n{out.stdout}\n{out.stderr}")
            return out.stdout
        version=run(args.lean,"--version").strip()
        if "4.19.0" not in version:raise RuntimeError(f"Expected Lean 4.19.0, got {version}")
        for f in sorted(stage.glob("*.lean")):
            run(args.lean,f.name)
            print(f"PASS {f.name}")
        for name,file in JSON_TESTS.items():
            compare(json.loads(run(sys.executable,name)),file)
        run(sys.executable,"experiment.py")
        compare(json.loads((stage/"results/experiment.json").read_text()),"experiment.json")
        run(sys.executable,"optimize_groups.py")
        compare(json.loads((stage/"results/group_budget.json").read_text()),"group_budget.json")
        run(sys.executable,"reproduce_foundations.py")
        print("PASS reproduce_foundations.py")
        if args.sources or args.download:
            sources=args.sources.resolve() if args.sources else pathlib.Path(d)/"sources"
            cmd=[sys.executable,"benchmark_colorchecker.py","--sources",str(sources)]
            if args.download:cmd.append("--download")
            result=json.loads(run(*cmd))
            compare(result,"colorchecker_benchmark.json")
            compare(summarize_benchmark(result),"colorchecker_summary.json")
            sensitivity=json.loads(run(*cmd,"--step","5"))
            compare(sensitivity,"colorchecker_sensitivity_5nm.json")
            compare(summarize_benchmark(sensitivity),"colorchecker_sensitivity_summary.json")
        else:
            print("SKIP measured-data benchmark: specify --download or --sources")
        print("All requested checks passed.")
if __name__=="__main__":main()
