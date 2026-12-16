import pandas as pd
from src.config import ID_COL, TARGET, TEST_FILE, TRAIN_FILE, TEST_SIZE, RANDOM_STATE, MODEL_NUM_COLS, MODEL_CAT_COLS, MODEL_BIN_COLS, DATE_COL
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.base import BaseEstimator, TransformerMixin


def remove_duplicate_customers(df: pd.DataFrame) -> pd.DataFrame:
    """Drop customers duplicated on every column except the ID (keep the first occurrence)."""
    feature_cols = [c for c in df.columns if c != ID_COL]
    return df.drop_duplicates(subset=feature_cols, keep="first").reset_index(drop=True)

def split_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Returns (train, test)"""
    train_df, test_df = train_test_split(
    df, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=df[TARGET]
    )   
    return train_df, test_df

def save_splits(train: pd.DataFrame, test: pd.DataFrame) -> None:
    """Save splits (train and test) in data/processed"""
    train.to_csv(TRAIN_FILE, index=False)
    test.to_csv(TEST_FILE, index=False)

def build_preprocessor() -> ColumnTransformer:
    """Return an UNFITTED preprocessor. It learns its statistics
    (medians, means, std, categories) only when .fit() is called on train."""
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),  # Income has NaN
        ("scaler", StandardScaler()),                   # same scale for LogReg
    ])

    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, MODEL_NUM_COLS),
            ("cat", OneHotEncoder(handle_unknown="ignore"), MODEL_CAT_COLS),
            ("bin", "passthrough", MODEL_BIN_COLS),     # already 0/1
        ],
        remainder="drop",   # ID, Z_*, Dt_Customer, Year_Birth, Response...
    )

class TenureAdder(BaseEstimator, TransformerMixin):
    """Add tenure_days = days between Dt_Customer and a reference date learned on train."""

    def fit(self, X, y=None):
        self.reference_date_ = X[DATE_COL].max()   # learned on train only
        return self

    def transform(self, X):
        X = X.copy()
        X["tenure_days"] = (self.reference_date_ - X[DATE_COL]).dt.days
        return X
    