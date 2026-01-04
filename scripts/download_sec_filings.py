from sec_edgar_downloader import Downloader
from pathlib import Path

# ---------------- CONFIG ----------------
BASE_DIR = Path("data/raw/sec")
BASE_DIR.mkdir(parents=True, exist_ok=True)

TICKERS = ["JPM", "BAC", "GS"]
FORMS = ["10-K", "10-Q"]

COMPANY_NAME = "FinAgentX Research"
EMAIL = "research@example.com"
# ---------------------------------------


def main():
    # Positional args ONLY (works across all versions)
    dl = Downloader(
        COMPANY_NAME,
        EMAIL,
        str(BASE_DIR)
    )

    for ticker in TICKERS:
        print(f"\n📥 Downloading filings for {ticker}")

        for form in FORMS:
            # OLDEST API: only (form, ticker)
            dl.get(form, ticker)

    print("\n✅ SEC download completed.")


if __name__ == "__main__":
    main()
