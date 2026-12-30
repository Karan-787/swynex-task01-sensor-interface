import csv, subprocess, sys
CASES = [
 ("T01","Normal input","practice-data","rows=24 valid=24 invalid=0"),
 ("T02","Missing or empty input","synthetic-missing","value: missing"),
 ("T03","Constraint violation","synthetic-violation","value: outside 0 to 100 V"),
 ("T04","Empty file","synthetic-empty","ERROR: header must be"),
]
results = []
for tid, name, stem, expected in CASES:
    p = subprocess.run([sys.executable,"sensor.py",f"{stem}.csv",f"{stem}-checked.csv"],capture_output=True,text=True)
    observed = (p.stdout + p.stderr).strip()
    log = f"{tid}.log"
    open(log,"w").write(f"$ python sensor.py {stem}.csv {stem}-checked.csv\n{observed}\nexit={p.returncode}\n")
    results.append(dict(test_id=tid,test_case=name,expected=expected,observed=observed.replace("\n"," | "),
                        pass_fail="PASS" if expected in observed else "FAIL",evidence=log))
with open("validation-results.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
for r in results: print(r["test_id"],r["pass_fail"],r["observed"])
