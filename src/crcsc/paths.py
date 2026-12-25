"""All paths come from configs/default.yaml; large files go under output_root."""
from pathlib import Path
import yaml

REPO = Path(__file__).resolve().parents[2]
CONFIG_PATH = REPO / "configs" / "default.yaml"


def load_config(path: Path = CONFIG_PATH) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


CFG = load_config()
ROOT = REPO / CFG["output_root"]      # an absolute output_root overrides REPO
DATA = ROOT / "data"
GEN = ROOT / "gen"
OUTCOMES = ROOT / "outcomes"
# small outputs (reports, tables, figures) are kept in the repo
RESULTS = REPO / "results"
FIGURES = REPO / "results" / "figures"
SPLITS = DATA / "splits.json"


def gen_path(model: str, dataset: str, stage: str) -> Path:
    return GEN / model / dataset / f"{stage}.jsonl"


def ensure_dirs() -> None:
    for d in (DATA, GEN, OUTCOMES, RESULTS, FIGURES):
        d.mkdir(parents=True, exist_ok=True)
