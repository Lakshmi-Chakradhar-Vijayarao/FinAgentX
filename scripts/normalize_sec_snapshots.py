from pathlib import Path
import re
import shutil

RAW_BASE = Path("data/raw/sec/sec-edgar-filings")
OUT_BASE = Path("data/inputs")

ENTITIES = ["JPM", "BAC", "GS"]
FORMS = ["10-K", "10-Q"]
VALID_YEARS = {"2021", "2022", "2023"}


def extract_year_from_accession(accession: str) -> str | None:
    # accession like: 0000019617-21-000236 → year = 2021
    match = re.search(r"-(\d{2})-", accession)
    if not match:
        return None
    yy = int(match.group(1))
    return f"20{yy:02d}"


def normalize():
    for entity in ENTITIES:
        print(f"\n📦 Normalizing {entity}")
        entity_out = OUT_BASE / entity
        entity_out.mkdir(parents=True, exist_ok=True)

        for form in FORMS:
            form_dir = RAW_BASE / entity / form
            if not form_dir.exists():
                continue

            for accession_dir in form_dir.iterdir():
                year = extract_year_from_accession(accession_dir.name)
                if year not in VALID_YEARS:
                    continue

                src = accession_dir / "full-submission.txt"
                if not src.exists():
                    continue

                dst = entity_out / f"{year}_{form}.txt"

                # Keep latest filing per year (overwrite is fine)
                shutil.copyfile(src, dst)

                print(f"  ✔ {dst.name}")

    print("\n✅ Snapshot normalization complete.")


if __name__ == "__main__":
    normalize()
