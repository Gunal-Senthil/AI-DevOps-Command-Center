from agents.coordinator import Coordinator

coordinator = Coordinator()

question = input("You: ")

response = coordinator.run(question)

for name, item in response["results"].items():

    print(f"\n========== {name.upper()} ==========\n")

    print(item["result"])

    print("\nAI Analysis:\n")

    print(item["analysis"])

print("\n========== INCIDENT REPORT ==========\n")

print(response["incident"])