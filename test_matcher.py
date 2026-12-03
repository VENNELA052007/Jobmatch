# Run:  pytest

from app import app
from matcher import clean_skills, match_jobs, skills_to_learn

JOBS = [
    {"title": "Web Intern", "company": "A", "location": "Delhi", "remote": False,
     "skills": ["html", "css", "javascript"]},
    {"title": "Python Intern", "company": "B", "location": "Pune", "remote": True,
     "skills": ["python", "sql"]},
    {"title": "Java Dev", "company": "C", "location": "Pune", "remote": False,
     "skills": ["java"]},
]


def test_clean_skills():
    assert clean_skills("Python, HTML , css,, ML") == {"python", "html", "css", "machine learning"}


def test_score_and_order():
    results = match_jobs({"python", "html", "css"}, JOBS)
    assert [r["job"]["title"] for r in results] == ["Web Intern", "Python Intern"]
    assert results[0]["score"] == 67           # 2 of 3 skills
    assert results[0]["missing"] == ["javascript"]


def test_no_common_skill_is_skipped():
    assert match_jobs({"python"}, JOBS)[0]["job"]["title"] == "Python Intern"
    assert len(match_jobs({"python"}, JOBS)) == 1


def test_city_and_remote_filters():
    # a city search keeps jobs in that city plus remote jobs
    titles = [r["job"]["title"] for r in match_jobs({"python", "html"}, JOBS, city="delhi")]
    assert titles == ["Python Intern", "Web Intern"]
    assert all(r["job"]["remote"] for r in match_jobs({"python", "html"}, JOBS, remote_only=True))


def test_skills_to_learn():
    results = match_jobs({"html", "python"}, JOBS)
    assert dict(skills_to_learn(results)) == {"css": 1, "javascript": 1, "sql": 1}


def test_page_loads():
    client = app.test_client()
    page = client.get("/?skills=python,html,css").get_data(as_text=True)
    assert "matching jobs" in page
