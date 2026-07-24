from agents.orchestrator import Orchestrator

orchestrator = Orchestrator()

question = input("You: ")

tasks = orchestrator.build_tasks(question)

print()

for task in tasks:
    print(task)