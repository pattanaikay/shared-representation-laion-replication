# Phase 1D: Colab portability runbook — corrected revision 3

Run these cells in a fresh Google Colab runtime with **Runtime > Change runtime type > T4 GPU**. Do not use a previous runtime's installed packages or files.

Canonical executable notebook: [`phase1d-colab-clean.ipynb`](phase1d-colab-clean.ipynb). Upload that distinctly named file to Colab and run it from top to bottom.

## 1. Clone the pinned sources

```bash
%%bash
set -euxo pipefail
REPO=/content/replication
UPSTREAM="$REPO/external/shared-representations"

if [ ! -d "$REPO/.git" ]; then
  git clone https://github.com/pattanaikay/shared-representation-laion-replication.git "$REPO"
fi
if [ ! -d "$UPSTREAM/.git" ]; then
  mkdir -p "$REPO/external"
  git clone https://github.com/memory-formation/shared-representations.git "$UPSTREAM"
fi

git -C "$UPSTREAM" checkout --detach c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5
test "$(git -C "$UPSTREAM" rev-parse HEAD)" = "c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5"
git -C "$REPO" rev-parse HEAD
git -C "$UPSTREAM" rev-parse HEAD
```


## 2. Create the Python 3.10 environment

Colab's default Python must be checked first. If it is not 3.10, create a 3.10 environment with `uv` and use its interpreter for every command below.

```bash
%%bash
set -euxo pipefail
cd /content/replication
python --version
python -m pip install -q uv
python -m uv python install 3.10
python -m uv venv --clear --seed --python 3.10 /content/replication/.venv
/content/replication/.venv/bin/python --version
/content/replication/.venv/bin/python -m pip --version
```

The remaining commands use `/content/replication/.venv/bin/python` explicitly, with `python -m pip` for installs, so the notebook kernel's default Python cannot silently change the result.

## 3. Install and verify

```bash
%%bash
set -euxo pipefail
PY=/content/replication/.venv/bin/python
test -x "$PY"
$PY -m pip install --upgrade pip
$PY -m pip install -r /content/replication/external/shared-representations/requirements.txt
$PY -m pip install pyarrow
$PY -m pip install -e /content/replication/external/shared-representations
$PY -m pip check
$PY -c "import sys, torch; print(sys.version); print(torch.__version__); print(torch.version.cuda); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'no GPU')"
```

## 4. Run the same smoke test twice

```bash
/content/replication/.venv/bin/python /content/replication/tests/test_synthetic_rsa.py
/content/replication/.venv/bin/python /content/replication/tests/test_synthetic_rsa.py
```

Save the complete output. The expected result is one passing test on each run.

## 5. Run the original derivative-only check

Download only the two files needed for this numeric/figure check from the pinned [Figshare derivative release](https://doi.org/10.6084/m9.figshare.30753239). No raw NSD data or full archive is needed.

```bash
%%bash
set -euxo pipefail
ROOT=/content/replication/external/shared-representations/derivatives
mkdir -p "$ROOT/metadata" "$ROOT/nsd"

curl -fL --retry 3 https://ndownloader.figshare.com/files/60008063 \
  -o "$ROOT/metadata/hcp.csv"
curl -fL --retry 3 https://ndownloader.figshare.com/files/60008018 \
  -o "$ROOT/nsd/rsa_subject_subject_alignment_shift_1_joined.parquet"

printf '%s  %s\n' \
  '8e23e17741ad81c1aeb07c8bba646998' "$ROOT/metadata/hcp.csv" \
  'cad20ded1d410a0ac45083786d20c49e' "$ROOT/nsd/rsa_subject_subject_alignment_shift_1_joined.parquet" \
  | md5sum -c -
```

Run the original notebook's imports, data aggregation, scatter/power-law figure, and correlation cells in the Python 3.10 venv. This avoids Colab's broken secondary Jupyter-kernel configuration and intentionally excludes only the optional fsaverage surface-rendering cells.

```bash
%%bash
set -euxo pipefail
PY=/content/replication/.venv/bin/python
cd /content/replication/external/shared-representations/5_notebooks
MPLBACKEND=Agg "$PY" - <<'PY' | tee /content/replication/phase1d_14_inter_vs_within_rsa.log
import json
from pathlib import Path

notebook = json.loads(Path("14_inter_vs_within_rsa.ipynb").read_text(encoding="utf-8"))
namespace = {"__name__": "__main__", "__file__": "14_inter_vs_within_rsa.ipynb"}
for index in (2, 4, 6, 8, 10):
    code = "".join(notebook["cells"][index]["source"])
    if index == 2:
        code = code.replace("from convergence.plotting import plot_faverage_parcelation\\n", "")
    exec(compile(code, f"14_inter_vs_within_rsa.ipynb#cell-{index}", "exec"), namespace)
PY
test -f /content/replication/external/shared-representations/figures/14_inter_vs_within_rsa/01_inter_vs_within_rsa.svg
```

Record the output figure and at least one numerical value from the notebook as the derivative-only anchor.

## 6. Record the result

```bash
%%bash
set -euxo pipefail
cd /content/replication
PY=/content/replication/.venv/bin/python
ROOT=/content/replication/external/shared-representations/derivatives
FIG=/content/replication/external/shared-representations/figures/14_inter_vs_within_rsa/01_inter_vs_within_rsa.svg
LOG=/content/replication/phase1d_14_inter_vs_within_rsa.log

date -u
git rev-parse HEAD
git -C external/shared-representations rev-parse HEAD
"$PY" -c "import sys, torch; print(sys.version); print(torch.__version__); print(torch.version.cuda); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'no GPU')"
"$PY" -m pip check
"$PY" -m pip freeze | tee /content/replication/phase1d_colab_resolved_dependencies.txt
cat "$LOG"
md5sum "$ROOT/metadata/hcp.csv" "$ROOT/nsd/rsa_subject_subject_alignment_shift_1_joined.parquet"
sha256sum "$LOG" "$FIG"
```

Copy the following into the Phase 1D section of the experiment log:

- UTC date and Colab runtime type
- `git rev-parse HEAD` for both repositories
- Python, PyTorch, CUDA, and GPU versions
- `pip check` output
- both smoke-test results
- derivative archive checksum/version
- original notebook numerical anchor or the exact blocker

Only after these values are recorded should 1D be checked off in `TODO.md`.
