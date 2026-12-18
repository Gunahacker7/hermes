#!/usr/bin/env python3
"""
PDF Bundle Tool - Merge multiple PDFs into one for Jarvis Creates
Author: Hermes (Guna sir)
Purpose: Package multiple books/chapters into a single PDF for sale
"""

from pypdf import PdfWriter, PdfReader
import sys
import os


def merge_pdfs(input_files, output_file="bundled.pdf"):
    """
    Merge multiple PDF files into one.
    
    Args:
        input_files: List of PDF file paths to merge
        output_file: Output PDF file path
    """
    writer = PdfWriter()
    
    for pdf_file in input_files:
        if not os.path.exists(pdf_file):
            print(f"Warning: {pdf_file} not found, skipping")
            continue
        
        reader = PdfReader(pdf_file)
        print(f"Added {pdf_file} ({len(reader.pages)} pages)")
        
        for page in reader.pages:
            writer.add_page(page)
    
    if len(writer.pages) == 0:
        print("Error: No pages to merge")
        return False
    
    with open(output_file, "wb") as output:
        writer.write(output)
    
    print(f"✓ Created {output_file} ({len(writer.pages)} pages total)")
    return True


def create_toc(input_files, output_toc="table_of_contents.txt"):
    """
    Generate a simple table of contents for the bundle.
    
    Args:
        input_files: List of PDF file paths
        output_toc: Output text file path
    """
    with open(output_toc, "w") as f:
        f.write("PDF Bundle Table of Contents\n")
        f.write("=" * 40 + "\n\n")
        
        for i, pdf_file in enumerate(input_files, 1):
            reader = PdfReader(pdf_file)
            title = reader.metadata.title if reader.metadata and reader.metadata.title else os.path.basename(pdf_file)
            f.write(f"{i}. {title} ({len(reader.pages)} pages)\n")
    
    print(f"✓ Created {output_toc}")
    return True


if __name__ == "__main__":
    # Example usage for Jarvis Creates:
    # - Combine multiple chapters into one book
    # - Bundle activity book pages into a single PDF
    # - Merge coloring book sections
    
    if len(sys.argv) < 2:
        print("Usage: merge_pdfs.py <input1.pdf> <input2.pdf> ... [output.pdf]")
        print("\nExample:")
        print("  merge_pdfs.py chapter1.pdf chapter2.pdf chapter3.pdf mybook.pdf")
        sys.exit(1)
    
    input_files = sys.argv[1:-1]
    output_file = sys.argv[-1] if sys.argv[-1].endswith('.pdf') else "bundled.pdf"
    
    if merge_pdfs(input_files, output_file):
        create_toc(input_files)
