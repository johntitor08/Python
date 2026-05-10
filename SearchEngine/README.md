# Semantic Search Engine

This is a FastAPI-based semantic search engine using Sentence Transformers.

## Setup

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate the virtual environment (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install required packages:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app:app --reload
```

Then open your browser at [http://127.0.0.1:8000](http://127.0.0.1:8000) to use the search engine.

## Project Structure

```
SearchEngine/
├─ app.py
├─ requirements.txt
├─ README.md
├─ data/
│  └─ train.csv
├─ search/
│  ├─ __init__.py
│  └─ engine.py
├─ static/
│  ├─ index.html
│  ├─ style.css
│  └─ script.js
├─ tests/  # optional, not required for running
└─ .venv/  # virtual environment
```
