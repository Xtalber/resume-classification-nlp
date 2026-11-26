"""Data loader for Resume / Document Classification (Multi-Domain Text Corpus)."""
from pathlib import Path
import pandas as pd
import requests

URL = "https://raw.githubusercontent.com/susanli2016/PyCon-Canada-2019-NLP-tutorial/master/bbc-text.csv"


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    base = Path(data_dir) if data_dir else Path("data/raw")
    base.mkdir(parents=True, exist_ok=True)
    csv_path = base / "bbc-text.csv"
    if not csv_path.exists():
        resp = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
        resp.raise_for_status()
        csv_path.write_bytes(resp.content)
    df = pd.read_csv(csv_path)
    df["category_id"] = pd.Categorical(df["category"]).codes
    return df[["text", "category_id"]], "category_id"
