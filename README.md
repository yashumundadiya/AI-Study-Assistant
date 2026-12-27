# AI Study Assistant 📚

A beginner-friendly AI web app that reads PDF study notes and helps students learn through:
- Questions and answers grounded in uploaded notes
- Exam-ready or simple summaries
- Multiple-choice practice quizzes with answers and explanations

## Tech stack
- Python
- Streamlit
- PyPDF
- Google Gemini API (`google-genai`)

## 1. Requirements
Install Python 3.10 or newer.

## 2. Set up the project

```bash
# Create and activate a virtual environment
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 3. Add your Gemini API key

Get an API key from [Google AI Studio](https://aistudio.google.com/).

Choose **one** method:

**Method A — Streamlit secrets (recommended)**

Create `.streamlit/secrets.toml` and add:

```toml
GEMINI_API_KEY = "paste_your_key_here"
```

**Method B — Environment variable**

Set `GEMINI_API_KEY` in your terminal or hosting provider's secrets settings.

Never commit your real API key to GitHub. The `.gitignore` file excludes the local secrets file.

## 4. Run the app

```bash
streamlit run app.py
```

Your browser should open the local app. Upload a text-based PDF and try the Ask, Summarise, and Quiz tabs.

## Project structure

```text
AI-Study-Assistant/
├── .streamlit/
│   └── secrets.toml.example
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Current limitations
- Scanned/image-only PDFs need OCR; OCR is not included in this first version.
- The app sends extracted PDF text to the Gemini API when you request an AI response.
- For very large PDFs, only the first 80,000 characters are included in the AI context in this starter version.
- API availability, model names, quotas and pricing can change. Check Google's current documentation before deployment.

## Next improvements
1. Add OCR for scanned PDFs.
2. Add page-aware retrieval for large books.
3. Save chat history and quiz scores.
4. Add user accounts and deployment.
5. Add tests and automated checks.
