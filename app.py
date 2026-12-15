import re


def version(s):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+){3}",s):
        raise ValueError
    return tuple(map(int,s.split(".")))


def run(x):
    reasons = []
    if not x.get("solution") or (x.get("source"),x.get("target")) not in [("Dev","Test"),("Test","Prod")]:
        reasons.append("route")
    if x.get("managed") is not True or x.get("checksPassed") is not True:
        reasons.append("artifact or tests")
    try:
        if version(x["candidate"]) <= version(x["installed"]):
            reasons.append("version must increase")
    except (KeyError, ValueError, TypeError):
        reasons.append("invalid version")
    if not isinstance(x.get("required"),list) or not isinstance(x.get("connections"),list) or set(x["required"])-set(x["connections"]):
        reasons.append("connections")
    if x.get("target")=="Prod" and x.get("approved") is not True:
        reasons.append("approval")
    return {"status":"Blocked" if reasons else "Eligible", "reasons":reasons}


if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    inputs = json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "sample.json").read_text(encoding="utf8"))
    for item in inputs:
        print(json.dumps(run(item), ensure_ascii=False))
