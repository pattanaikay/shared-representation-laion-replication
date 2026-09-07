# Phase 1D: Colab portability runbook

Run these cells in a fresh Google Colab runtime with **Runtime > Change runtime type > T4 GPU**. Do not use a previous runtime's installed packages or files.

## 1. Clone the pinned sources

```bash
%cd /content
!git clone https://github.com/pattanaikay/shared-representation-laion-replication.git replication
%cd /content/replication
!git clone https://github.com/memory-formation/shared-representations.git external/shared-representations
!git -C external/shared-representations checkout c1ebe1d4f1fd49e5f4f53b09f8c3d2a6acfb12e5
```


## 2. Create the Python 3.10 environment

Colab's default Python must be checked first. If it is not 3.10, create a 3.10 environment with `uv` and use its interpreter for every command below.

```bash
!python --version
!pip install -q uv
!uv python install 3.10
!uv venv --python 3.10 /content/replication/.venv
```

The remaining commands use `/content/replication/.venv/bin/python` and `/content/replication/.venv/bin/pip` explicitly, so the notebook kernel's default Python cannot silently change the result.

## 3. Install and verify

```bash
/content/replication/.venv/bin/pip install --upgrade pip
/content/replication/.venv/bin/pip install -r /content/replication/external/shared-representations/requirements.txt
/content/replication/.venv/bin/pip install -e /content/replication/external/shared-representations
/content/replication/.venv/bin/pip check
/content/replication/.venv/bin/python -c "import sys, torch; print(sys.version); print(torch.__version__); print(torch.version.cuda); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'no GPU')"
```

## 4. Run the same smoke test twice

```bash
/content/replication/.venv/bin/python /content/replication/tests/test_synthetic_rsa.py
/content/replication/.venv/bin/python /content/replication/tests/test_synthetic_rsa.py
```

Save the complete output. The expected result is one passing test on each run.

## 5. Run the original derivative-only check

The notebook needs these files, which are not committed to this repository:

- `derivatives/metadata/hcp.csv`
- `derivatives/nsd/rsa_subject_subject_alignment_shift_1_joined.parquet`
- `derivatives/nsd/rsa_subject_subject_alignment_shift_1_separated.parquet`

Obtain them from the pinned Figshare derivative archive (`10.6084/m9.figshare.30753239`) and place them under `/content/replication/external/shared-representations/derivatives/`. Do not commit the archive or any restricted data.

Then open and run `external/shared-representations/5_notebooks/14_inter_vs_within_rsa.ipynb` from its own directory. Record the output figure and at least one numerical value from the notebook as the derivative-only anchor.

## 6. Record the result

Copy the following into the Phase 1D section of the experiment log:

- UTC date and Colab runtime type
- `git rev-parse HEAD` for both repositories
- Python, PyTorch, CUDA, and GPU versions
- `pip check` output
- both smoke-test results
- derivative archive checksum/version
- original notebook numerical anchor or the exact blocker

Only after these values are recorded should 1D be checked off in `TODO.md`.
