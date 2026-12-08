import json, sys, os
H = os.path.dirname(os.path.abspath(__file__))
d = {c["id"]: c for c in json.load(open(f"{H}/plain.json"))}
for i in map(int, sys.argv[1:]):
    c = d[i]; print("#####", i, "by", c["by"], "v", c["ver"], "sec", c["sec"], "|", c["title"], "| refs:", c["refs"])
    print("PRE:", c["pre"]); print("STEPS:", c["steps"]); print("EXP:", c["exp"]); print()
