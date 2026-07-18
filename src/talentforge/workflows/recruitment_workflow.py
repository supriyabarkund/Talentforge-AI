from talentforge.crew.crew_builder import HRCrew

class RecruitmentWorkflow:

    def __init__(self):
        self.crew = HRCrew()

    def execute(self, query: str):

        return self.crew.run(query)