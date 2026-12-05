from pathlib import Path



# ---------------------------------------------------------------------------
# Project paths
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"


# ---------------------------------------------------------------------------
# Source documents
# ---------------------------------------------------------------------------

GDV_AUB_FILENAME = "gdv_aub.pdf"

GDV_AUB_RAW_PATH = RAW_DATA_DIR / "gdv" / "aub" / GDV_AUB_FILENAME



