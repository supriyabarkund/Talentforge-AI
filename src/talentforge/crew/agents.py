from crewai import Agent
from talentforge.core.config import settings
from talentforge.crew.tools.resume_tool import ResumeCrewTool
from talentforge.crew.tools.policy_tool import PolicyCrewTool
from .prompts import *
from .llm import llm

planner_agent = Agent(
    role="Planner",
    goal="Plan HR workflow",
    backstory=PLANNER_ROLE,
    llm=llm,
    verbose=True,
)

research_agent = Agent(
    role="Researcher",
    goal="Collect HR information",
    backstory=RESEARCH_ROLE,
    tools=[
        ResumeCrewTool(),
        PolicyCrewTool(),
    ],
    llm=llm,
    verbose=True,
)

analyst_agent = Agent(
    role="Analyst",
    goal="Analyze collected information",
    backstory=ANALYST_ROLE,
    llm=llm,
    verbose=True,
)

reviewer_agent = Agent(
    role="Reviewer",
    goal="Review accuracy",
    backstory=REVIEWER_ROLE,
    llm=llm,
    verbose=True,
)

writer_agent = Agent(
    role="Writer",
    goal="Generate HR report",
    backstory=WRITER_ROLE,
    llm=llm,
    verbose=True,
)