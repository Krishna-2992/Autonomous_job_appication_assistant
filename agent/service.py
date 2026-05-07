from agent.controller import AgentController

def evaluate_job_description(job_description: str, resume_latex: str):
    controller = AgentController(
        job_description=job_description,
        resume_latex=resume_latex,
    )
    return controller.run()