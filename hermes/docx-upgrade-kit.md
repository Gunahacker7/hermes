# DOCX Document Generation & Editing Upgrade Kit — Jarvis Creates

Learned via `anthropics/skills/docx` skill.

## Core Capabilities Added
1. **Document Creation via `docx` (npm):** Creating professional `.docx` files (proposals, client invoices, reports) with proper A4 sizing, typography, custom margins, tables with explicit dual widths, and bullet lists without literal bullets.
2. **Document Editing:** Unpacking `.docx` (ZIP archive), running `merge_runs.py` to coalesce fragmented XML runs, editing XML (`word/document.xml`), and re-zipping securely.
3. **Advanced Features:** Adding tracked changes (redlines with author/date), automated comments (`comment.py`), and headless conversion to PDF via LibreOffice (`soffice`) for visual verification with `pdftoppm`.

## Application for Jarvis Creates
- Professional client proposals and agreements for Web Development ($79–$249) and Power BI dashboards ($25).
- Clean digital product manuals (Garuda Puranam eBook, Kids Activity Book companion guides) formatted to professional publishing standards.
- Zero-cost, local-first document generation without external cloud dependencies.
