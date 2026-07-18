class WorkflowRouter:

    CREW_KEYWORDS = {
        "resume",
        "candidate",
        "recruitment",
        "hire",
        "screen",
        "interview",
        "job description",
        "cv",
    }

    def route(self, query):

        query = query.lower()

        if any(word in query for word in self.CREW_KEYWORDS):
            print(f"inside workflow router executing crew ==============================")
            return "crew"

        return "graph"