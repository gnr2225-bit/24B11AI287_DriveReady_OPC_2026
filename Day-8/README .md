# Sweet Crumbs — Day 8 AI Workforce
A LangGraph workshop project with Marketing, Sales & Support, Operations and a supervisor. Sample menu, hours and FAQ facts replace unavailable Day 4–7 files; they are not verified business information.

## Windows setup
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env and enter your own Groq API key and an available model.
.\.venv\Scripts\python.exe app.py
.\.venv\Scripts\python.exe -m pytest -q
```
Chroma may download its default embedding model on first FAQ use. Groq requires internet and an available model. The terminal operator acts as the owner; this is not authenticated production software. Each message starts a fresh request; missing details must be supplied together in a new message.

## Architecture
START → supervisor → sales / marketing → supervisor. Complete sales orders route to owner approval → operations or decline → supervisor → END. Operations saves a CSV row only after approval. Marketing only drafts. See ROLE_CARDS.md and TeamState in team.py.

## Sign-off
Run the five scenarios in tests/tests.csv. Inspect data/orders.csv after approval and verify decline adds no row. Inspect team.log for decisions. The pytest suite uses fake workers to test routing, approval and loop protection without API costs. It does not verify real Groq or Chroma behavior.

## Break it on purpose
Run `python -m pytest -q tests/test_team.py -k loop`. The test substitutes a supervisor that repeatedly selects sales, removes its stopping rules, and sets recursion_limit=6. Expected: GraphRecursionError, no invoice. This deliberately broken router is isolated from the normal app. Actual test results depend on running the suite locally.

## GitHub
Extract the ZIP and upload its contents (including .gitignore and .env.example). Never upload .env, team.log, generated orders or Chroma data. Do not claim live sign-off until you have run it. The sample invoice is a workshop receipt, not a statutory tax invoice.
