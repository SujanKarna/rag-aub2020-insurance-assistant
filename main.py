from pathlib import Path

# ============================================================================
# Configuration
# ============================================================================
#
# Centralized paths and document configuration.
# Keeping these values in settings.py avoids hard-coding paths throughout
# the pipeline.
#

from config.paths import (
    GDV_AUB_RAW_PATH,
)

from config.settings import (
    GDV_AUB_URL,
)

# ============================================================================
# Extraction
# ============================================================================
#
# Responsible for obtaining the source document and converting the PDF into
# our internal document representation.
#

from src.downloader import download_document


# ============================================================================
# Pipeline
# ============================================================================

def run_pipeline() -> None:
    """
    Run the complete insurance document ingestion pipeline.
    Pipeline:
        1. Download source document
    """
    print("\n" + "=" * 80)
    print("Starting rag-aub2020-insurance-assistant pipeline")
    print("=" * 80)


    # ========================================================================
    # STEP 1 - Download source document
    # ========================================================================

    print("\n[1] Downloading GDV AUB document...")

    provenance = download_document(
        url=GDV_AUB_URL,
        destination=GDV_AUB_RAW_PATH,
    )

    print(
        f"Document : {provenance.file_name}"
    )

    print(
        f"Location : {provenance.file_path}"
    )

    print(
        f"Size     : {provenance.file_size} bytes"
    )

    print(
        f"SHA-256  : {provenance.sha256}"
    )



# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    run_pipeline()