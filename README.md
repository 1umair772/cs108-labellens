# LabelLens: Packaged Food Ingredient Scanner

## What This Project Is
LabelLens is our CS-108 semester project at NUST SEECS (BSAI-A-2026). It is a simple web app that reads the ingredient list straight from a photo of a food packet.

Most scanner apps ask for a barcode, which doesn't work well in Pakistan because many local and imported snacks aren't in global databases. Instead, you can upload a photo of the back of the wrapper (or take one with your camera). The app reads the text, lets you fix any typos from glare or folds, and checks the ingredients against our own list stored locally.

You can turn on the checks you care about in the sidebar:
- **Halal Check:** Flags Haram and doubtful (Mushbooh) ingredients and E-numbers (like E120, E441, E471, E476).
- **Sugar / Diabetic Check:** Spots hidden sugars (like maltodextrin, dextrose, liquid glucose).
- **Allergy Check:** Flags common allergens (like peanuts, tree nuts, soy, wheat/gluten, milk, eggs, sesame).

Results show up in simple colors: **Red (Avoid)**, **Yellow (Be Careful / Unverified)**, and **Green (Looks Safe)**, along with a short note explaining why. Every scan is also saved in a history tab so you can look back at what you checked before.

### Group Members
- **Muhammad Umair Ghouri** (597564) — `ocr_pipeline.py`, `requirements.txt` (photo cleanup, text reading, GitHub & Streamlit setup)
- **Raamis Faisal Usmani** (584045) — `db_manager.py`, `analyzer.py` (database, ingredient list, typo fixing, matching rules)
- **Syed Aoun Mehdi** (593903) — `app.py` (web page layout, upload/camera buttons, results view, history tab)

## Tools & Libraries We Used
- **Python 3.12** (works best with all the libraries below)
- **Streamlit** — builds the web page, buttons, checkboxes, and history tab
- **OpenCV** — cleans up photos (turns them black-and-white, boosts contrast, sharpens blurry text)
- **EasyOCR** — reads the English text off the wrapper photo
- **thefuzz** — catches slightly misspelled words during matching
- **SQLite** — built-in database (`labellens.db`) to store ingredients and past scans
- **NumPy & Pillow** — basic image handling

## How to Run It

1. Download the project:
```bash
git clone https://github.com/1umair772/cs108-labellens.git
cd cs108-labellens
```

2. Install the required packages (use `py -3.12` on Windows if you have newer Python versions installed):
```bash
py -3.12 -m pip install -r requirements.txt
```

3. Start the app:
```bash
py -3.12 -m streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`. The first time it runs, it sets up `labellens.db` on its own and downloads the English text-reading model once. After that, it works offline.

## Links
- **GitHub:** https://github.com/1umair772/cs108-labellens