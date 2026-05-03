import json

from agent.evaluator import Evaluator
from agent.memory import Memory
from agent.openai import call_openai
from agent.planner import Planner
from tools.job_search import search_jobs
from tools.resume_parser import parse_resume
from utils.json_formatter import format_json_response

class AgentController:
    def __init__(
        self,
        goal: str,
        location: str = "india",
        limit: int = 5,
        resume_path: str | None = None,
    ):
        self.goal = goal
        self.location = location
        self.limit = limit
        self.planner = Planner()
        self.evaluator = Evaluator()
        self.memory = Memory()
        self.job_responses = []
        self.resume = parse_resume(resume_path)

    def run(self):
        print(f"Agent started with goal: {self.goal}")

        steps = self.planner.create_plan(self.goal)
        print(f"Plan: {steps}")

        jobs = search_jobs(self.goal, location=self.location, limit=self.limit)
        if not jobs:
            return {
                "goal": self.goal,
                "location": self.location,
                "plan": steps,
                "resume": self.resume,
                "job_responses": [],
                "message": "No jobs found for the provided search.",
            }

        system_prompt = "You are an expert technical talent acquisition specialist."

        for job in jobs:
            prompt = self._build_match_prompt(job["job_description"])
            response = call_openai(system_prompt, prompt)
            formatted_json = format_json_response(response)
            print(f"Evaluation for job: {job['job_title']}")
            print(f"Response: {formatted_json}")
            result = {
                "job_title": job["job_title"],
                "company": job.get("company"),
                "apply_link": job.get("apply_link"),
                "evaluation": formatted_json,
            }
            self.job_responses.append(result)
            self.memory.store(result)

        return {
            "goal": self.goal,
            "location": self.location,
            "plan": steps,
            "resume": self.resume,
            "job_responses": self.job_responses,
        }

    def _build_match_prompt(self, job_description: str) -> str:
        return """
Looking into the provided job description and the resume provided, suggest whether the resume is compatible for applying for the job or not. If having significant difference in skill & experience, just provide a 'NO' in the json response. If the resume is good enough for the job but there are some of the improvements required, provide a 'YES' in the json response and also suggest the exact & necessary improvements required to make the resume more compatible for the job in short and crisp format. The response should be in the following json format with compatible as key and improvements as key if compatible is 'YES':

{{
  "compatible": "YES | NO",
  "improvements": ["short improvement 1", "short improvement 2"]
}}

=========================

JOB DESCRIPTION: {job_description}

=========================

RESUME: {resume}
""".format(
            job_description=job_description,
            resume=json.dumps(self.resume, indent=2),
        )
