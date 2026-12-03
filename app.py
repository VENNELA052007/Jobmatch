# app.py
# Run:  python app.py   then open http://127.0.0.1:5000

from flask import Flask, render_template, request

from matcher import clean_skills, load_jobs, match_jobs, skills_to_learn

app = Flask(__name__)
jobs = load_jobs()


@app.route("/")
def home():
    skills_text = request.args.get("skills", "")
    city = request.args.get("city", "")
    remote_only = request.args.get("remote_only") == "yes"

    results = None
    learn = []
    if skills_text.strip():
        my_skills = clean_skills(skills_text)
        results = match_jobs(my_skills, jobs, city, remote_only)
        learn = skills_to_learn(results)

    return render_template("index.html", skills=skills_text, city=city,
                           remote_only=remote_only, results=results, learn=learn,
                           total_jobs=len(jobs))


if __name__ == "__main__":
    app.run(debug=True)
