# Fabric GSM Calculator

**Roll Number:** 25TE002  
**Assigned Topic:** Fabric GSM Calculator  
**Department:** Textile Engineering  
**Framework:** Streamlit

## Project purpose
This web application estimates woven fabric GSM (grams per square metre) using:
- EPI (Ends Per Inch)
- PPI (Picks Per Inch)
- Warp yarn count
- Weft yarn count

It also classifies the estimated fabric as Light, Medium or Heavy.

## Features
1. Input EPI and PPI.
2. Input warp and weft yarn count.
3. Select yarn count system: Ne or Tex.
4. Enter warp and weft crimp allowance.
5. Calculate warp GSM, weft GSM and total estimated fabric GSM.
6. Display the fabric category: Light, Medium or Heavy.
7. Show a bar chart and calculation method.

## Calculation method
If yarn count is in Ne:

`Tex = 590.5 / Ne`

Warp contribution:

`Warp GSM = (EPI × 39.37 × Warp Tex / 1000) × (1 + Warp Crimp / 100)`

Weft contribution:

`Weft GSM = (PPI × 39.37 × Weft Tex / 1000) × (1 + Weft Crimp / 100)`

Total:

`Fabric GSM = Warp GSM + Weft GSM`

If yarn count is already in Tex, the entered Tex value is used directly.

## Fabric category guide
- Light: below 150 GSM
- Medium: 150 to 300 GSM
- Heavy: above 300 GSM

These are simple indicative ranges for this student project; fabric categories can vary by end use and textile specification.

## Project files
- `app.py` — Streamlit application
- `requirements.txt` — required Python packages
- `README.md` — project documentation

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

5. Open the local address shown in the terminal, usually `http://localhost:8501`.

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository.
2. Upload `app.py`, `requirements.txt` and `README.md`.
3. Sign in to Streamlit Community Cloud with GitHub.
4. Select the repository and choose `app.py` as the main file.
5. Deploy the application.

## Important note
This is a theoretical GSM estimator. Actual fabric GSM may differ because of finishing, shrinkage, sizing, moisture regain and variations in yarn and fabric construction.
