# Job Match

A small web app: enter your skills and it shows which jobs fit you, how well (as a %), which skills you already have, and which ones you're missing.

It also shows **"Learn these next"**: the missing skills that appear in the most of your matched jobs.

Built with Python, Flask, HTML and CSS.

## How matching works

1. Your skills are split by commas, made lowercase, and different names are joined into one (for example "mysql" becomes "sql").
2. For each job, I use Python sets:
   - `have = job_skills & my_skills`
   - `missing = job_skills - my_skills`
3. Score = how many of the job's skills you have, as a percentage. Jobs with no common skill are skipped.
4. Jobs are sorted by score. When two scores are equal, the job with fewer missing skills comes first.
5. You can filter by city (remote jobs are always included) or show remote jobs only.

## Files

- `app.py`: the Flask app (one page)
- `matcher.py`: all the matching logic
- `templates/index.html`: the page
- `static/style.css`: the styling
- `data/jobs.json`: 24 sample jobs I wrote myself
- `test_matcher.py`: tests

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000. Run the tests with `pytest`.

## What I'd add next

- Real job data instead of sample jobs
- Upload a resume and pick out the skills automatically
- Save searches in a database
