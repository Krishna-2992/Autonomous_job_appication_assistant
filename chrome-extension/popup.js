const API_BASE_URL = "http://127.0.0.1:8000";

const resumeFileInput = document.getElementById("resumeFile");
const scrapeButton = document.getElementById("scrapeButton");
const evaluateButton = document.getElementById("evaluateButton");
const jobDescriptionTextarea = document.getElementById("jobDescription");
const statusEl = document.getElementById("status");
const resultEl = document.getElementById("result");

function setStatus(message, isError = false) {
  statusEl.textContent = message;
  statusEl.style.color = isError ? "#b91c1c" : "#0f172a";
}

function setResult(html) {
  resultEl.innerHTML = html;
}

async function readResumeFile(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result);
    reader.onerror = () => reject(new Error("Failed to read resume file."));
    reader.readAsText(file, "utf-8");
  });
}

async function scrapeJobDescription() {
  setStatus("Scraping page content...");
  setResult("");

  try {
    const [tab] = await chrome.tabs.query({
      active: true,
      currentWindow: true,
    });

    if (!tab?.id) {
      throw new Error("Could not find active tab.");
    }

    const results = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: () => {
        const KEYWORDS = [
          "responsibilities",
          "requirements",
          "skills",
          "experience",
          "qualification",
          "job description",
        ];

        function scoreElement(el) {
          if (!el || !el.innerText) return 0;

          if (el.closest("header, footer, nav, aside")) return 0;

          const text = el.innerText.trim();
          if (text.length < 300) return 0;

          let score = 0;

          // Length weight
          score += Math.min(text.length / 100, 40);

          // Keyword boost
          const lower = text.toLowerCase();
          KEYWORDS.forEach((k) => {
            if (lower.includes(k)) score += 15;
          });

          //Structure density
          const pCount = el.querySelectorAll("p, li").length;
          score += pCount * 2;

          // Visibility filter
          const style = window.getComputedStyle(el);
          if (
            style.display === "none" ||
            style.visibility === "hidden" || 
            style.height === "0px" ||
            style.width === "0px"
          ) {
            score -= 100;
          }

          return score;
        }

        function cleanText(text) {
          return text
            .replace(/\s+/g, " ")
            .replace(/\n+/g, "\n")
            .trim();
        }

        const candidates = document.querySelectorAll(
          "div, section, article"
        );

        let bestElement = null;
        let maxScore = 0;

        candidates.forEach((el) => {
          const score = scoreElement(el);
          if (score > maxScore) {
            maxScore = score;
            bestElement = el;
          }
        });

        if (!bestElement) return null;

        return {
          title: document.title,
          url: location.href,
          jobDescription: cleanText(bestElement.innerText),
        };
      },
    });

    const payload = results?.[0]?.result;

    if (!payload || !payload.jobDescription) {
      throw new Error("No job description text found on this page.");
    }

    jobDescriptionTextarea.value = payload.jobDescription;
    setStatus("Job description loaded from page.");
  } catch (error) {
    setStatus(error.message || "Scrape failed.", true);
  }
}

async function evaluate() {
  const jobDescription = jobDescriptionTextarea.value.trim();
  const file = resumeFileInput.files?.[0];

  if (!file) {
    setStatus("Please choose a .tex resume file.", true);
    return;
  }

  if (!jobDescription) {
    setStatus("Please load or paste the job description.", true);
    return;
  }

  setStatus("Evaluating resume against this job posting...");
  setResult("");
  evaluateButton.disabled = true;
  scrapeButton.disabled = true;

  try {
    const latexText = await readResumeFile(file);

    const response = await fetch(
      `${API_BASE_URL}/api/evaluate-job-description`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          job_description: jobDescription,
          resume_latex: latexText,
        }),
      }
    );

    const payload = await response.json();
    if (!response.ok) {
      throw new Error(payload.detail || "Evaluation failed.");
    }

    const evaluation = payload.evaluation || {};
    const compatible = evaluation.compatible || "Unknown";
    const improvements = Array.isArray(evaluation.improvements)
      ? evaluation.improvements
      : [];

    let html = `<h2>Recommendation</h2>
                <p><strong>Compatible:</strong> ${compatible}</p>`;

    if (compatible === "YES" && improvements.length) {
      html += "<h3>Recommended tweaks</h3><ul>";
      improvements.forEach((item) => {
        html += `<li>${item}</li>`;
      });
      html += "</ul>";
    } else if (compatible === "NO") {
      html += `<p>
        The resume is not a strong match for this role.
        Consider updating skills and experience.
      </p>`;
    } else {
      html += "<p>No improvements were returned.</p>";
    }

    setResult(html);
    setStatus("Evaluation complete.");
  } catch (error) {
    setStatus(error.message || "Evaluation failed.", true);
  } finally {
    evaluateButton.disabled = false;
    scrapeButton.disabled = false;
  }
}

scrapeButton.addEventListener("click", scrapeJobDescription);
evaluateButton.addEventListener("click", evaluate);