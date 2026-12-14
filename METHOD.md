# Original analysis routines

Selected functions from the first implementation, table6.py. These excerpts show the method and depend on the original analysis environment. Use [the standalone program](reproduce.py) for the limited offline replay.

~~~python
def pct(x):
    import numpy as np
    q16, q50, q84 = np.percentile(x, MAP["percentiles"]["q"])
    return float(q16), float(q50), float(q84)

def fmt(v, d):
    return float("{0:.{1}f}".format(v, d))

def grade(printed, comp, d):
    unit = 10.0 ** (-d)
    diffs = [round(abs(a - b) / unit, 6) for a, b in zip(printed, comp)]
    return {"computed": comp, "printed": printed, "last_digit_units": diffs, "exact": max(diffs) == 0,
            "within_rule": max(diffs) <= MAP["rules"]["max_last_digit_units"]}
~~~
