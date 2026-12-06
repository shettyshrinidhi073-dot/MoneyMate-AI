# MoneyMate AI Chatbot

MoneyMate AI is a beginner-friendly personal finance chatbot built with Python and Streamlit. It works **without an API key** by using predefined keyword-based responses.

## Features
- Finance FAQ chatbot
- Expense tracker
- Expense dashboard and category chart
- Savings calculator
- CSV export for expense records

## Requirements
- Python 3.9 or newer
- Internet connection for installation and Streamlit hosting

## Run locally
1. Open a terminal in this folder.
2. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   streamlit run app.py
   ```

4. Open the local URL shown in the terminal (usually http://localhost:8501).

## Deploy on Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. Sign in at https://share.streamlit.io/ using GitHub.
3. Choose **Create app** and select your repository and `app.py`.
4. Click **Deploy**.

No API secrets are needed.

## Important note
This is a rule-based educational chatbot, not a generative AI model. Expense records are held in Streamlit session state and are not saved permanently to a database. Do not enter sensitive financial or account information.
