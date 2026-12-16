import pandas as pd
from src.config import PAST_CAMPAIGN_COLS, REFERENCE_YEAR, MNT_COLS, PURCHASE_COLS, MARITAL_MAPPING, EDUCATION_MAPPING


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add stateless features (nothing learned from the data). Returns a copy."""
    df = df.copy()
    df["age"] = REFERENCE_YEAR - df["Year_Birth"]
    df["children"] = df["Kidhome"] + df["Teenhome"]
    df["has_children"] = (df["children"] > 0).astype(int)
    df["total_spent"] = df[MNT_COLS].sum(axis=1)
    df["total_purchases"] = df[PURCHASE_COLS].sum(axis=1)
    df["total_accepted_cmp"] = df[PAST_CAMPAIGN_COLS].sum(axis=1)

    df["Marital_Status"] = df["Marital_Status"].map(MARITAL_MAPPING)
    df["Education"] = df["Education"].map(EDUCATION_MAPPING)
    for col in ["Marital_Status", "Education"]:
        assert df[col].notna().all(), f"Unknown category in {col}"
    return df
