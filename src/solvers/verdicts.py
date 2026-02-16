Verdict = int

VERDICTS = {
    "AC": 0,
    "CE": 1,
    "PC": 2,
    "WA": 4,
    "RE": 8,
    "TLE": 16,
    "MLE": 32,
    "OLE": 64,
    "UKE": 128,
    "ILE": 256,
    "SKIP": 512
}


def to_string(verdict: Verdict) -> str:
    res = ""

    for key, val in VERDICTS.items():
        if verdict & val:
            res += " " + key + ","

    res.lstrip()
    res.rstrip(',')
    return res
