from agents.orchestrator import Orchestrator
from agents.router import Router
from parsers.parser_manager import ParserManager
from agents.analyzer import Analyzer
from agents.incident_agent import IncidentAgent
from memory.history import MemoryHistory


class Coordinator:

    def __init__(self):

        # Task Planner
        self.orchestrator = Orchestrator()

        # Executes Commands
        self.router = Router()

        # Parses Command Output
        self.parser = ParserManager()

        # AI Analyzer
        self.analyzer = Analyzer()

        # Incident Generator
        self.incident = IncidentAgent()

        # Conversation Memory
        self.memory = MemoryHistory()

    # =====================================================
    # Main Entry Point
    # =====================================================

    def run(self, question):

        tasks = self.orchestrator.build_tasks(question)

        results = {}
        aggregated = {}

        multi_task = len(tasks) > 1

        print("\n==============================")
        print("AI DEVOPS EXECUTION STARTED")
        print("==============================")
        for task in tasks:

            key = f"{task.tool}_{task.action}"

            print(f"\nExecuting -> {key}")

            plan = {
                "tool": task.tool,
                "action": task.action
            }

            # =================================================
            # Execute Command
            # =================================================

            result = self.router.execute(plan)

            # =================================================
            # Parse Output
            # =================================================

            parsed = self.parser.parse(
                task.tool,
                task.action,
                result
            )

            # =================================================
            # AI Analysis
            # =================================================

            if multi_task:

                aggregated[key] = parsed if parsed else {
                    "raw_output": result
                }

                analysis = parsed if parsed else result

            else:

                analysis = self.analyzer.analyze(
                    question,
                    parsed if parsed else result
                )

            # =================================================
            # Save Result
            # =================================================

            results[key] = {
                "tool": task.tool,
                "action": task.action,
                "plan": plan,
                "result": result,
                "parsed": parsed,
                "analysis": analysis
            }

            # =================================================
            # Save Memory
            # =================================================

            self.memory.add(
                question,
                plan,
                result
            )

        print("\n==============================")
        print("AI DEVOPS EXECUTION FINISHED")
        print("==============================")

        # =====================================================
        # Overall AI Summary
        # =====================================================

        summary = None

        if multi_task:

            summary = self.analyzer.analyze(
                question,
                aggregated
            )

        # =====================================================
        # Incident Report
        # =====================================================

        incident = self.incident.investigate(
            question,
            results
        )

        return {
            "summary": summary,
            "results": results,
            "incident": incident
        }