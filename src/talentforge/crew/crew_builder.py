from crewai import Crew
from crewai import Process

from .agents import (
    planner_agent,
    research_agent,
    analyst_agent,
    reviewer_agent,
    writer_agent,
)

from .tasks import create_tasks

class HRCrew:
    """HR Crew for managing the recruitment workflow."""
    def run(self, user_request: str):
        print(f"inside creu run ==================================")
        print(f"inside creu run : {user_request}==================================")
        tasks = create_tasks(user_request)

        crew = Crew(
            agents=[
                planner_agent,
                research_agent,
                analyst_agent,
                reviewer_agent,
                writer_agent,
            ],
            tasks=tasks,
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff()

        print(f" crew result ============================================:{result}")

        return result