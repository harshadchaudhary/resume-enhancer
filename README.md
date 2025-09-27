# Resume Enhancer — PDF Resume Generator (Python)

A small, portable Python project that converts structured resume data (JSON) into a clean, professional PDF resume.
You can include this project on your GitHub and add the zip to your resume portfolio.

## Contents
- `generate_pdf.py` — main script. Usage: `python generate_pdf.py sample_resume.json output.pdf`
- `sample_resume.json` — example resume data you can edit.
- `requirements.txt` — install dependencies with `pip install -r requirements.txt`
- `styles.css` — placeholder CSS (for future HTML templates).
- `README.md` — this file.

## Features
- Produces a simple, readable, ATS-friendly PDF using ReportLab.
- Easy to customize (fonts, spacing, sections).
- Fully offline; no external APIs.

## Quick start
1. Create and activate a virtual environment (recommended).
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Generate a PDF from the sample:
   ```
   python generate_pdf.py sample_resume.json my_resume.pdf
   ```
4. Open `my_resume.pdf`.

## Customize
- Edit `sample_resume.json` to insert your details.
- Tweak `generate_pdf.py` if you want different layout, colors or fonts.

## License
MIT — modify freely for your portfolio or college project.

