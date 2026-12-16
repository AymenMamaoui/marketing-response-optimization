# Configurations
"""This file should contain the informations about :
        - Dataset's (both raw and processed) paths
        - column's name of each dataset
        - column's separator
        - date format
        - Our target
        - new columns names in case we rename them ...
"""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]   # project root

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

MARKETING_FILE = RAW_DATA_DIR / "marketing_campaign.csv"
AB_TEST_FILE =  RAW_DATA_DIR / "marketing_AB.csv"

FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"

TRAIN_FILE = PROCESSED_DATA_DIR / "train.csv"
TEST_FILE = PROCESSED_DATA_DIR / "test.csv"
TEST_SIZE = 0.2

MARKETING_SEP = ";"
DATE_FORMAT = "%Y-%m-%d"

REFERENCE_YEAR = 2014 # Train dataset reference year 2014-06-29
MNT_COLS = ['MntWines', 'MntFruits', 'MntMeatProducts', 'MntFishProducts', 'MntSweetProducts', 'MntGoldProds']
PURCHASE_COLS = ['NumWebPurchases', 'NumCatalogPurchases', 'NumStorePurchases']
# Marital_Status: 8 raw categories -> lives as a couple or alone.
# "YOLO" and "Absurd" (2-3 customers each) are ambiguous: assumed "alone".
MARITAL_MAPPING = {
    "Married": "couple",
    "Together": "couple",
    "Single": "alone",
    "Divorced": "alone",
    "Widow": "alone",
    "Alone": "alone",
    "YOLO": "alone",
    "Absurd": "alone",
}
# Education: 5 raw categories -> 3 ordered levels.
EDUCATION_MAPPING = {
    "Basic": "undergraduate",
    "2n Cycle": "undergraduate",
    "Graduation": "graduate",
    "Master": "postgraduate",
    "PhD": "postgraduate",
}


RANDOM_STATE = 42

TARGET = "Response"

ID_COL = "ID"

DATE_COL = "Dt_Customer"

CATEGORICAL_COLS = ['Education', 'Marital_Status']

NUMERICAL_COLS = ['Year_Birth', 'Income', 'Kidhome', 'Teenhome', 'Recency', 'MntWines', 'MntFruits', 'MntMeatProducts', 'MntFishProducts', 'MntSweetProducts', 'MntGoldProds', 'NumDealsPurchases', 'NumWebPurchases', 'NumCatalogPurchases', 'NumStorePurchases', 'NumWebVisitsMonth']

PAST_CAMPAIGN_COLS = ['AcceptedCmp3', 'AcceptedCmp4', 'AcceptedCmp5', 'AcceptedCmp1', 'AcceptedCmp2']

BINARY_COLS = PAST_CAMPAIGN_COLS + ["Complain"]

CONSTANT_COLS = ['Z_CostContact', 'Z_Revenue']

MARKETING_COLUMNS = [ID_COL, TARGET, DATE_COL] + CATEGORICAL_COLS + BINARY_COLS + CONSTANT_COLS + NUMERICAL_COLS 
assert len(MARKETING_COLUMNS) == 29 # just to make sure that the number of columns is correct after importing

# Lists of columns used by the model after adding the new features
# Excluded on purpose: ID, Response (target), Z_CostContact / Z_Revenue (constant),
# Year_Birth (replaced by age), Dt_Customer (-> tenure_days)
MODEL_NUM_COLS = (
    ["Income", "Recency", "age", "Kidhome", "Teenhome", "children",
     "total_spent", "total_purchases", "total_accepted_cmp",
     "NumDealsPurchases", "NumWebVisitsMonth", "tenure_days"]
    + MNT_COLS + PURCHASE_COLS
)
MODEL_CAT_COLS = CATEGORICAL_COLS                 # already ["Education", "Marital_Status"]
MODEL_BIN_COLS = BINARY_COLS + ["has_children"]   # AcceptedCmp1-5 + Complain
_model_cols = MODEL_NUM_COLS + MODEL_CAT_COLS + MODEL_BIN_COLS
assert len(_model_cols) == len(set(_model_cols)), "Duplicate column in model lists"

AB_RENAMED_MAP = {"user id":"user_id", "test group":"test_group", "converted":"converted", "total ads":"total_ads", "most ads day":"most_ads_day", "most ads hour": "most_ads_hour"}
AB_TEST_COLUMNS = list(AB_RENAMED_MAP) # AB_TEST_COLUMNS WILL CONTAIN JUST THE KEYS(WHICH ARE THE ORIGINAL NAMES OF THE COLUMNS) NOT THE VALUES
AB_GROUP_COL = "test_group"
AB_TARGET = "converted"
AB_INDEX_COL = "Unnamed: 0"