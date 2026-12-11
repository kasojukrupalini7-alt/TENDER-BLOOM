# TENDER BLOOM

TENDER BLOOM is a Streamlit prototype for **government tender discovery and procurement management**. This version focuses only on tenders; it does not include agriculture, farmers, produce listings or buyer marketplace features.

## Main user dashboards

- **Business / Contractor:** search and filter sample tenders, save tenders, review a bid eligibility checklist, upload a tender PDF (demo only), and use a simulated tender assistant.
- **Government Official:** create sample tender notices, view tender records, and review a fictional bid-comparison table.

## Deploy on Streamlit Community Cloud

1. Upload `app.py`, `requirements.txt`, `README.md`, `.gitignore`, and the `.streamlit` folder to your GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app**, choose your repository and branch, and set the main file path to `app.py`.
4. Select **Deploy**.

## Prototype limitations

All tender records and bid comparisons are fictional sample data. The app does not connect to live government tender portals, provide production authentication or role permissions, store records permanently, extract text from uploaded PDFs, or connect to a real AI service. The AI assistant is simulated. Do not use demo outputs for actual procurement decisions.
