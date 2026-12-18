# PDF Bundle Tool - Jarvis Creates

A simple Python tool to merge multiple PDFs into one bundle for Jarvis Creates products.

## Files

- `merge_pdfs.py` - Main script to merge PDF files
- `README.md` - This file

## Usage

```bash
python3 merge_pdfs.py <input1.pdf> <input2.pdf> ... [output.pdf]
```

Example:
```bash
python3 merge_pdfs.py chapter1.pdf chapter2.pdf chapter3.pdf mybook.pdf
```

## Features

- Merge multiple PDF files into one
- Automatic table of contents generation
- Error handling for missing files
- Page count reporting

## Dependencies

- pypdf (for PDF operations)
- Python 3.6+

## Use Cases

- Combine multiple chapters into one book
- Bundle activity book pages into a single PDF
- Merge coloring book sections
- Package multiple resources for sale
