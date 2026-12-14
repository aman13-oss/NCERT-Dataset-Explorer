# NCERT Dataset Explorer

Python-based dataset validation tool developed for
OpenCode'26 RAGUnderPressure Task 02.

## Features

- Class-wise PDF and physical page counting.
- Manifest page count verification.
- Unique Page ID validation.
- Missing and duplicate page detection.
- Missing PDF error reporting.
- Non-zero exit code when validation fails.

## Requirements

- Python 3.12.10
- PyMuPDF

## Installation

pip install -r requirements.txt

## Dataset Setup

Download NCERT_RAG_DATA using the official
RAGUnderPressure repository instructions.

Use data/manifest.json and data/pages.jsonl
from the official repository.

## Run

python explore_dataset.py --dataset /path/to/NCERT_RAG_DATA --manifest /path/to/data/manifest.json --pages /path/to/data/pages.jsonl

## Verified Results

| Class | PDFs | Pages |
|---|---:|---:|
| Class 11 | 19 | 252 |
| Class 12 | 13 | 228 |
| Total | 32 | 480 |

- Unique Page IDs: 480
- Validation errors: 0
- Empty-folder test: 32 problems detected, exit code 1.

## AI Assistance

ChatGPT assisted with implementation, debugging,
documentation and Git commands.

## Dataset Privacy

Original PDFs and extracted textbook content
are not included in this repository.
