"""Two-proportion experiment analysis."""
import math

def solve(data):
    a, b = data
    x, n = a
    y, m = b
    if min(n, m) <= 0 or not (0 <= x <= n and 0 <= y <= m):
        raise ValueError("Invalid counts")
    p = (x+y)/(n+m)
    se = math.sqrt(p*(1-p)*(1/n+1/m))
    z = (y/m-x/n)/se if se else 0
    return {"control_rate": x/n, "treatment_rate": y/m,
            "absolute_lift": y/m-x/n, "p_value": math.erfc(abs(z)/math.sqrt(2))}

if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("demo.json")
    print(json.dumps(solve(json.loads(path.read_text(encoding="utf-8"))), indent=2))
