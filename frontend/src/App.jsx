import { useState } from "react";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

const initialForm = {
  goal: "AI Engineer",
  location: "india",
  limit: 3,
};

function App() {
  const [form, setForm] = useState(initialForm);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API_BASE_URL}/api/job-match`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          ...form,
          limit: Number(form.limit),
        }),
      });

      const payload = await response.json();
      if (!response.ok) {
        throw new Error(payload.detail || "Request failed");
      }

      setData(payload);
    } catch (submitError) {
      setError(submitError.message);
    } finally {
      setLoading(false);
    }
  }

  function updateField(event) {
    const { name, value } = event.target;
    setForm((current) => ({
      ...current,
      [name]: value,
    }));
  }

  return (
    <div className="page-shell">
      <main className="app-card">
        <section className="hero">
          <p className="eyebrow">Autonomous Job Application Assistant</p>
          <h1>Check how well your resume fits live job roles.</h1>
          <p className="subcopy">
            Search a target role, evaluate your resume against matching jobs, and
            review focused improvements from the backend agent.
          </p>
        </section>

        <section className="panel">
          <form className="search-form" onSubmit={handleSubmit}>
            <label>
              Target role
              <input
                name="goal"
                value={form.goal}
                onChange={updateField}
                placeholder="AI Engineer"
              />
            </label>

            <label>
              Location
              <input
                name="location"
                value={form.location}
                onChange={updateField}
                placeholder="india"
              />
            </label>

            <label>
              Number of jobs
              <input
                name="limit"
                type="number"
                min="1"
                max="20"
                value={form.limit}
                onChange={updateField}
              />
            </label>

            <button type="submit" disabled={loading}>
              {loading ? "Analyzing..." : "Run Job Match"}
            </button>
          </form>
        </section>

        {error ? <p className="error-banner">{error}</p> : null}

        {data ? (
          <section className="results-grid">
            <article className="panel">
              <h2>Resume Snapshot</h2>
              <p><strong>Goal:</strong> {data.goal}</p>
              <p><strong>Location:</strong> {data.location}</p>
              <p><strong>Skills:</strong> {(data.resume.skills || []).join(", ") || "Not extracted"}</p>
              <p><strong>Experience:</strong> {data.resume.experience || "Not extracted"}</p>
              <p><strong>Education:</strong> {data.resume.education || "Not extracted"}</p>
            </article>

            <article className="panel">
              <h2>Execution Plan</h2>
              <ul className="chip-list">
                {data.plan.map((step) => (
                  <li key={step}>{step}</li>
                ))}
              </ul>
            </article>
          </section>
        ) : null}

        {data?.job_responses?.length ? (
          <section className="job-list">
            {data.job_responses.map((job, index) => (
              <article className="job-card" key={`${job.job_title}-${index}`}>
                <div className="job-card-top">
                  <div>
                    <h3>{job.job_title || "Untitled role"}</h3>
                    <p>{job.company || "Unknown company"}</p>
                  </div>
                  <span
                    className={`pill ${
                      job.evaluation.compatible === "YES" ? "yes" : "no"
                    }`}
                  >
                    {job.evaluation.compatible || "Unknown"}
                  </span>
                </div>

                <div className="improvements">
                  <h4>Recommended improvements</h4>
                  {Array.isArray(job.evaluation.improvements) && job.evaluation.improvements.length ? (
                    <ul>
                      {job.evaluation.improvements.map((item) => (
                        <li key={item}>{item}</li>
                      ))}
                    </ul>
                  ) : (
                    <p>No improvements returned.</p>
                  )}
                </div>

                {job.apply_link ? (
                  <a href={job.apply_link} target="_blank" rel="noreferrer">
                    Open job link
                  </a>
                ) : null}
              </article>
            ))}
          </section>
        ) : null}
      </main>
    </div>
  );
}

export default App;
