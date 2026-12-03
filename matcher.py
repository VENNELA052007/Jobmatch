# matcher.py
# Matches a person's skills to jobs and explains every match.

import json
from pathlib import Path

# Different ways people write the same skill
OTHER_NAMES = {
    "js": "javascript",
    "node.js": "javascript",
    "reactjs": "react",
    "react.js": "react",
    "mysql": "sql",
    "postgresql": "sql",
    "sqlite": "sql",
    "ml": "machine learning",
    "github": "git",
    "llms": "llm",
    "sklearn": "scikit-learn",
}


def load_jobs(path="data/jobs.json"):
    project_dir = Path(__file__).resolve().parent
    requested_path = Path(path)
    candidates = [
        requested_path if requested_path.is_absolute() else project_dir / requested_path,
        project_dir / "templates" / requested_path,
    ]

    for candidate in candidates:
        if candidate.is_file():
            with candidate.open(encoding="utf-8") as f:
                return json.load(f)

    raise FileNotFoundError(f"Could not find jobs file. Tried: {', '.join(map(str, candidates))}")


def clean_skills(text):
    # "Python, HTML , css,ML" -> {"python", "html", "css", "machine learning"}
    skills = set()
    for part in text.split(","):
        skill = part.strip().lower()
        if skill:
            skill = OTHER_NAMES.get(skill, skill)
            skills.add(skill)
    return skills


def match_jobs(my_skills, jobs, city="", remote_only=False):
    results = []
    for job in jobs:
        if remote_only and not job["remote"]:
            continue
        if city and city.lower() not in job["location"].lower() and not job["remote"]:
            continue

        job_skills = set(job["skills"])
        have = job_skills & my_skills        # skills in both
        missing = job_skills - my_skills     # skills the job needs that I don't have

        if not have:
            continue  # no common skill, so not a match

        score = round(len(have) / len(job_skills) * 100)
        results.append({
            "job": job,
            "score": score,
            "have": sorted(have),
            "missing": sorted(missing),
        })

    # best match first; if two scores are equal, fewer missing skills first
    results.sort(key=lambda r: (-r["score"], len(r["missing"])))
    return results


def skills_to_learn(results, top=5):
    # Counts which missing skill appears in the most matched jobs
    counts = {}
    for r in results:
        for skill in r["missing"]:
            counts[skill] = counts.get(skill, 0) + 1
    ranked = sorted(counts.items(), key=lambda item: -item[1])
    return ranked[:top]
