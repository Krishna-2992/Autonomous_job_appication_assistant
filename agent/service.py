from agent.controller import AgentController


def evaluate_job_matches(
    goal: str,
    location: str = "india",
    limit: int = 5,
    resume_path: str | None = None,
):
    controller = AgentController(
        goal=goal,
        location=location,
        limit=limit,
        resume_path=resume_path,
    )
    return controller.run()
