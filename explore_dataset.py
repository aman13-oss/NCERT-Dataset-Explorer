import argparse
import json
from pathlib import Path
from collections import Counter, defaultdict

import pymupdf


def main():
    parser = argparse.ArgumentParser(
        description="Explore and validate NCERT Biology dataset"
    )

    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--pages", type=Path, required=True)

    args = parser.parse_args()

    with args.manifest.open(encoding="utf-8") as file:
        manifest = json.load(file)

    documents = manifest["documents"]

    with args.pages.open(encoding="utf-8") as file:
        pages = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    statistics = defaultdict(
        lambda: {"pdfs": 0, "pages": 0}
    )

    errors = []

    page_ids = Counter(
        page["page_id"] for page in pages
    )

    page_positions = Counter(
        (page["document_id"], page["physical_page_number"])
        for page in pages
    )

    expected_positions = set()

    print("NCERT BIOLOGY DATASET EXPLORER")
    print("Dataset version:", manifest["corpus_version"])

    for document in documents:
        document_id = document["document_id"]
        class_number = str(document["class"])
        expected_count = document["physical_page_count"]

        relative_path = Path(document["relative_path"])

        if relative_path.parts[0] == "NCERT_RAG_DATA":
            relative_path = Path(*relative_path.parts[1:])

        pdf_path = args.dataset / relative_path

        statistics[class_number]

        for position in range(1, expected_count + 1):
            expected_positions.add((document_id, position))

        if not pdf_path.is_file():
            errors.append(f"Missing PDF: {pdf_path}")
            continue

        try:
            with pymupdf.open(pdf_path) as pdf:
                actual_count = len(pdf)
        except Exception as error:
            errors.append(f"Cannot open {pdf_path}: {error}")
            continue

        statistics[class_number]["pdfs"] += 1
        statistics[class_number]["pages"] += actual_count

        if actual_count != expected_count:
            errors.append(
                f"Page count mismatch: {pdf_path.name} "
                f"Expected={expected_count}, Actual={actual_count}"
            )

    for page_id, count in page_ids.items():
        if count > 1:
            errors.append(f"Duplicate Page ID: {page_id} ({count})")

    for position in sorted(expected_positions):
        count = page_positions[position]

        if count == 0:
            errors.append(f"Missing page position: {position}")
        elif count > 1:
            errors.append(f"Duplicate page position: {position}")

    for position in sorted(set(page_positions) - expected_positions):
        errors.append(f"Unexpected page position: {position}")

    print("\nDATASET SUMMARY")
    print("-" * 45)

    total_pdfs = 0
    total_pages = 0

    for class_number, stats in sorted(statistics.items()):
        print(
            f"Class {class_number}: "
            f"{stats['pdfs']} PDFs, "
            f"{stats['pages']} pages"
        )

        total_pdfs += stats["pdfs"]
        total_pages += stats["pages"]

    print("-" * 45)
    print("Total PDFs opened:", total_pdfs)
    print("Total physical pages:", total_pages)
    print("Registry entries:", len(pages))
    print("Unique Page IDs:", len(page_ids))

    print("\nVALIDATION RESULTS")

    if errors:
        for error in errors:
            print("-", error)

        print("\nTotal problems:", len(errors))
        print("Validation: FAILED")
        return 1

    print("Missing PDFs: None")
    print("Page count differences: None")
    print("Missing or duplicate page positions: None")
    print("Duplicate Page IDs: None")
    print("Validation: PASSED")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
