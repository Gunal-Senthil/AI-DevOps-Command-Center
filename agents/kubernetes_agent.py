from agents.router import Router
from agents.analyzer import Analyzer


class KubernetesAgent:

    def __init__(self):
        self.router = Router()
        self.analyzer = Analyzer()

    def execute(self, question, plan):

        result = self.router.execute(plan)

        analysis = self.analyzer.analyze(question, result)

        return {
            "result": result,
            "analysis": analysis
        }