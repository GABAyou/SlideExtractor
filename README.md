# SlideExtractor

A simple and efficient Python command-line tool to extract embedded images from PDF files. It uses `PyMuPDF` to extract raw image data streams directly without rendering entire pages, making it extremely fast and lightweight.

## Features
- Extracts all raw images embedded in a PDF.
- Blazing fast processing via `PyMuPDF`.
- Automatically names images based on their page and index.
- Saves extracted images into a dedicated directory (default: `./extracted_images`).

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/GABAyou/SlideExtractor.git
   cd SlideExtractor
   ```

2. Install the required dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
   *(Note: Use `py -m pip` on Windows if `python` is not recognized).*

## Usage

Run the script by providing the path to your PDF file:
```bash
python extract_images.py "path/to/document.pdf"
```

To specify a custom output directory, use the `-o` or `--output` flag:
```bash
python extract_images.py "path/to/document.pdf" -o "my_custom_folder"
```

## Requirements
- Python 3.6+
- [PyMuPDF](https://pymupdf.readthedocs.io/en/latest/) (imported as `fitz`)
