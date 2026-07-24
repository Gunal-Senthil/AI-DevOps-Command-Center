import ollama


class Planner:

    def __init__(self, model="qwen2.5:0.5b"):
        self.model = model

    def plan(self, question):

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": """
You are an AI Planner.

Your job is ONLY to decide which tool should execute.

Always return JSON.

Examples:

User: Check CPU usage
{
    "tool":"linux",
    "action":"cpu"
}

User: Check memory
{
    "tool":"linux",
    "action":"memory"
}

User: Check disk usage
{
    "tool":"linux",
    "action":"disk"
}

User: Show Kubernetes pods
{
    "tool":"kubernetes",
    "action":"pods"
}

User: Show Kubernetes nodes
{
    "tool":"kubernetes",
    "action":"nodes"
}

Never explain.
Return JSON only.
"""
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return response.message.content