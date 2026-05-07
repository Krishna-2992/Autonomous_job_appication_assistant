from agent.memory import Memory
from agent.openai import call_openai
from agent.planner import Planner
from tools.resume_parser import parse_resume_text
from utils.json_formatter import format_json_response

class AgentController:
    def __init__(
        self,
        goal: str = "",
        job_description: str | None = None,
        resume_latex: str | None = None,
    ):
        self.goal = goal
        self.planner = Planner()
        self.memory = Memory()
        self.job_description = job_description
        self.resume_latex = parse_resume_text(resume_latex) if resume_latex else None
    
    def run(self): 
        print(f"Agent started with goal: {self.goal}")
        steps = self.planner.create_plan(self.goal)
        print(f"Plan: {steps}")
        system_prompt = "You are an expert technical talent acquisition specialist."
        prompt = self._build_match_prompt(self.job_description)
        response = call_openai(system_prompt, prompt)
        print(response)
        formatted_json = format_json_response(response)
        return {
            "job_description": self.job_description,
            "resume": self.resume_latex,
            "evaluation": formatted_json,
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

RESUME: {resume_latex}
""".format(
            job_description=job_description,
            resume_latex=self.resume_latex,
        )
