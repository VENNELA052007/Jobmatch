const otherNames = {
  js: "javascript", "node.js": "javascript", reactjs: "react", "react.js": "react",
  mysql: "sql", postgresql: "sql", sqlite: "sql", ml: "machine learning",
  github: "git", llms: "llm", sklearn: "scikit-learn"
};
const jobsUrl = new URL("jobs.json", document.currentScript.src);

function cleanSkills(text) {
  return new Set(text.split(",").map(part => {
    const skill = part.trim().toLowerCase();
    return otherNames[skill] || skill;
  }).filter(Boolean));
}

async function loadJobs() {
  const response = await fetch(jobsUrl);
  if (!response.ok) throw new Error("Could not load jobs");
  return response.json();
}

document.getElementById("search").addEventListener("submit", async event => {
  event.preventDefault();
  const mySkills = cleanSkills(document.getElementById("skills").value);
  const city = document.getElementById("city").value.trim().toLowerCase();
  const remoteOnly = document.getElementById("remote-only").checked;
  const resultsElement = document.getElementById("results");
  const countElement = document.getElementById("count");
  const learnElement = document.getElementById("learn");

  try {
    const jobs = await loadJobs();
    const results = [];
    jobs.forEach(job => {
      if (remoteOnly && !job.remote) return;
      if (city && !job.location.toLowerCase().includes(city) && !job.remote) return;
      const jobSkills = new Set(job.skills);
      const have = [...jobSkills].filter(skill => mySkills.has(skill));
      if (!have.length) return;
      const missing = [...jobSkills].filter(skill => !mySkills.has(skill));
      results.push({ job, score: Math.round(have.length / jobSkills.size * 100), have, missing });
    });
    results.sort((a, b) => b.score - a.score || a.missing.length - b.missing.length);

    const counts = {};
    results.forEach(result => result.missing.forEach(skill => counts[skill] = (counts[skill] || 0) + 1));
    const learning = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 5);

    if (!results.length) {
      learnElement.hidden = true;
      countElement.hidden = true;
      resultsElement.innerHTML = '<p class="empty">No jobs match these skills. Try adding more skills or removing the city.</p>';
      return;
    }
    learnElement.hidden = !learning.length;
    learnElement.innerHTML = learning.length ? "<h2>Learn these next</h2><p>" +
      learning.map(([skill, count]) => `<span class="tag missing">${skill} (${count} jobs)</span>`).join("") + "</p>" : "";
    countElement.hidden = false;
    countElement.textContent = `${results.length} matching jobs`;
    resultsElement.innerHTML = results.map(result => `
      <article class="card">
        <span class="score">${result.score}%</span>
        <h2>${result.job.title}</h2>
        <p class="meta">${result.job.company} · ${result.job.location}${result.job.remote ? " · Remote OK" : ""}</p>
        <p>${result.have.map(skill => `<span class="tag have">${skill}</span>`).join("")}
        ${result.missing.map(skill => `<span class="tag missing">${skill}</span>`).join("")}</p>
      </article>`).join("");
  } catch (error) {
    resultsElement.innerHTML = `<p class="empty">${error.message}</p>`;
  }
});
