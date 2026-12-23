"""Summarize a ColorChecker benchmark JSON; standard library only."""
import json, pathlib, sys
def summarize_benchmark(d):
    rows=[(name,r) for name,v in d["cases"].items() for r in v["rows"]]
    return {"cases":len(rows),
      "all_contracts_pass_in_dataset":all(r["cs_geometry"]["contract_pass"] and r["whole_chart_codebook"]["contract_pass"] for _,r in rows),
      "strict_cost_improvements":sum(r["cs_geometry"]["cost"]<r["whole_chart_codebook"]["cost"]-1e-8 for _,r in rows),
      "low_error_cases":sum(r["epsilon_DE76"]<=3 for _,r in rows),
      "low_error_improvements":sum(r["epsilon_DE76"]<=3 and r["cs_geometry"]["cost"]<r["whole_chart_codebook"]["cost"]-1e-8 for _,r in rows),
      "same_as_ordinary_prepass":sum(r["ordinary_prepass_same_plan"] for _,r in rows),
      "mean_error_worse_total":sum(r["cs_geometry"]["error"]["mean"]>r["whole_chart_codebook"]["error"]["mean"]+1e-8 for _,r in rows),
      "mean_error_better_total":sum(r["cs_geometry"]["error"]["mean"]<r["whole_chart_codebook"]["error"]["mean"]-1e-8 for _,r in rows),
      "max_error_worse_total":sum(r["cs_geometry"]["error"]["max"]>r["whole_chart_codebook"]["error"]["max"]+1e-8 for _,r in rows),
      "cost_improvement_and_mean_error_worse":sum(r["cs_geometry"]["cost"]<r["whole_chart_codebook"]["cost"]-1e-8 and r["cs_geometry"]["error"]["mean"]>r["whole_chart_codebook"]["error"]["mean"]+1e-8 for _,r in rows),
      "global_transfer_failures":sum(r["transfer_global_error"]["max"]>r["epsilon_DE76"]+1e-8 for _,r in rows),
      "layout_permutation_cost_changes":sum(abs(r["cs_geometry"]["cost"]-r["permuted_layout_cost"])>1e-8 for _,r in rows),
      "transfer_failure_cases":[{"illumination_set":name,"fit":r["train"],"test":r["transfer"],"epsilon":r["epsilon_DE76"],"max":r["transfer_geometry_error"]["max"]} for name,r in rows if r["transfer_geometry_error"]["max"]>r["epsilon_DE76"]+1e-8]}

if __name__=="__main__":
    d=json.loads(pathlib.Path(sys.argv[1]).read_text())
    print(json.dumps(summarize_benchmark(d),indent=2))
