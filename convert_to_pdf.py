#!/usr/bin/env python3
"""
Script to convert markdown documentation files to PDF format.
"""

import os
import sys
import markdown
from weasyprint import HTML, CSS
from pathlib import Path

def convert_markdown_to_pdf(md_file_path, pdf_file_path):
    """Convert a markdown file to PDF."""
    try:
        # Read the markdown file
        with open(md_file_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
        
        # Add basic styling
        html_with_style = f"""
        <html>
        <head>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    margin: 40px;
                    line-height: 1.6;
                }}
                h1, h2, h3, h4, h5, h6 {{
                    color: #333;
                    margin-top: 24px;
                    margin-bottom: 16px;
                }}
                code {{
                    background-color: #f4f4f4;
                    padding: 2px 4px;
                    border-radius: 3px;
                    font-family: 'Courier New', monospace;
                }}
                pre {{
                    background-color: #f4f4f4;
                    padding: 12px;
                    border-radius: 5px;
                    overflow-x: auto;
                }}
                table {{
                    border-collapse: collapse;
                    width: 100%;
                    margin: 16px 0;
                }}
                th, td {{
                    border: 1px solid #ddd;
                    padding: 8px;
                    text-align: left;
                }}
                th {{
                    background-color: #f2f2f2;
                }}
                ul, ol {{
                    margin: 16px 0;
                    padding-left: 30px;
                }}
                li {{
                    margin: 8px 0;
                }}
            </style>
        </head>
        <body>
            {html}
        </body>
        </html>
        """
        
        # Convert HTML to PDF
        HTML(string=html_with_style).write_pdf(pdf_file_path)
        print(f"✅ Converted {md_file_path} to {pdf_file_path}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting {md_file_path}: {e}")
        return False

def main():
    """Main function to convert all markdown files to PDF."""
    print("Converting markdown files to PDF...")
    print("=" * 40)
    
    # Define the documentation folder
    doc_folder = Path("Documentation")
    if not doc_folder.exists():
        doc_folder.mkdir()
        print(f"Created Documentation folder: {doc_folder}")
    
    # List of markdown files to convert
    md_files = [
        "README.md",
        "FUNCTIONAL_ANALYSIS.md",
        "TECHNICAL_DOCUMENTATION.md",
        "PROJECT_COMPLETION_SUMMARY.md",
        "CLEANUP_SUMMARY.md"
    ]
    
    success_count = 0
    total_count = len(md_files)
    
    for md_file in md_files:
        if Path(md_file).exists():
            pdf_file = doc_folder / f"{Path(md_file).stem}.pdf"
            if convert_markdown_to_pdf(md_file, pdf_file):
                success_count += 1
        else:
            print(f"⚠️  File not found: {md_file}")
    
    print("\n" + "=" * 40)
    print(f"Conversion complete: {success_count}/{total_count} files converted successfully")
    print(f"PDF files saved to: {doc_folder.absolute()}")
    
    return 0 if success_count == total_count else 1

if __name__ == "__main__":
    sys.exit(main())