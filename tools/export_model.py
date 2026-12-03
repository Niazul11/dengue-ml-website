"""Re-embed the trained ANN in index.html.

Reads the fitted scikit-learn pipeline written by run.py in the analysis
repository (models/ann.joblib) and replaces the `const MODEL=...;` line in
index.html with its weights and preprocessing values.

Usage:
    python tools/export_model.py path/to/models/ann.joblib
"""
import json
import re
import sys
from pathlib import Path

import joblib
import numpy as np

model_path = Path(sys.argv[1])
index = Path(__file__).resolve().parents[1] / "index.html"

pipe = joblib.load(model_path)
pre, mlp = pipe.named_steps["preprocess"], pipe.named_steps["model"]
num, cat = pre.named_transformers_["numeric"], pre.named_transformers_["categorical"]
imp, scale = num.named_steps["impute"], num.named_steps["scale"]
cimp, enc = cat.named_steps["impute"], cat.named_steps["encode"]


def flat(a):
    return [round(float(x), 10) for x in np.ravel(a)]


model = {
    "numeric": list(pre.transformers_[0][2]),
    "median": flat(imp.statistics_),
    "indicator": [int(i) for i in imp.indicator_.features_],
    "mean": flat(scale.mean_),
    "scale": flat(scale.scale_),
    "categorical": list(pre.transformers_[1][2]),
    "mode": [str(x) for x in cimp.statistics_],
    "categories": [[str(c) for c in cats] for cats in enc.categories_],
    "W1": [flat(row) for row in mlp.coefs_[0]],
    "b1": flat(mlp.intercepts_[0]),
    "W2": flat(mlp.coefs_[1]),
    "b2": flat(mlp.intercepts_[1]),
}
html = index.read_text(encoding="utf-8")
new, n = re.subn(r"const MODEL=\{.*?\};", "const MODEL=" + json.dumps(model, separators=(",", ":")) + ";", html, count=1)
if n != 1:
    sys.exit("Could not find the MODEL line in index.html")
index.write_text(new, encoding="utf-8")
print(f"Updated {index.name}: {len(model['W1'])} inputs, {len(model['b1'])} hidden units")
