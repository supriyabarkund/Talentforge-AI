from talentforge.services.workflow_router import WorkflowRouter
from talentforge.graph.graph_builder import GraphBuilder
from talentforge.workflows.recruitment_workflow import RecruitmentWorkflow

class ChatWorkflow:

    def __init__(self):

        self.graph = GraphBuilder().get_graph()

        self.recruitment = RecruitmentWorkflow()

        self.router = WorkflowRouter()
    def execute(self, query: str):
        engine = self.router.route(query)

        if engine == "crew":
            return self.recruitment.execute(query)

        state = {
            "query": query,
            "intent": "",
            "tool_name": "",
            "action": "",
            "parameters": {},
            "tool_result": "",
            "retrieved_memory": "",
            "response": "",
        }

       
        return self.graph.invoke(state)
       