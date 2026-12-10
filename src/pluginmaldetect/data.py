"""Loading and splitting CIC-MalMem-2022 (Obfuscated-MalMem2022.csv)."""
from pathlib import Path
import os

import pandas as pd
from sklearn.model_selection import train_test_split

from .features import all_features

DEFAULT_CSV = Path(os.environ.get(
    "MALMEM_CSV", Path(__file__).resolve().parents[2] / "data" / "Obfuscated-MalMem2022.csv"))


def load(csv_path=DEFAULT_CSV):
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(
            f"{csv_path} not found. See data/README.md (or run scripts/download_data.sh).")
    df = pd.read_csv(csv_path)
    missing = set(all_features()) - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing expected columns: {sorted(missing)}")
    X = df[all_features()]
    y = (df["Class"].str.strip().str.lower() == "malware").astype(int)  # 1 = malware
    return X, y


def split(X, y, seed=42, test_size=0.30):
    """Stratified 70:30 split (paper Section 3.3)."""
    return train_test_split(X, y, test_size=test_size, stratify=y, random_state=seed)
