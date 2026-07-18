from crewai import Task
from .agents import (
    planner_agent,
    research_agent,
    analyst_agent,
    reviewer_agent,
    writer_agent,
)

def create_tasks(user_request: str):

    planner = Task(
        description=f"""
        Break this request into actionable steps.

        Request:
        {user_request}
        """,
        expected_output="Task breakdown",
        agent=planner_agent,
    )

    research = Task(
        description=f"""
            Research the candidate.
            If resume information is needed,
            use ResumeCrewTool.

            If HR policies are needed,
            use PolicyCrewTool.

            User request:

            {user_request}
        """,
        expected_output="Candidate analysis",
        agent=research_agent,
    )

    analysis = Task(
        description="Analyze collected information.",
        expected_output="Strengths and weaknesses",
        agent=analyst_agent,
    )

    review = Task(
        description="Review analysis.",
        expected_output="Verified analysis",
        agent=reviewer_agent,
    )

    writing = Task(
        description="Generate HR report.",
        expected_output="Professional report",
        agent=writer_agent,
    )

    return [
        planner,
        research,
        analysis,
        review,
        writing,
    ]