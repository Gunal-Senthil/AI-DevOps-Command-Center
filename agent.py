import ollama

from schemas import TOOLS
from prompts import SYSTEM_PROMPT


class DevOpsAgent:

    def __init__(self, model="qwen3:4b"):
        self.model = model

    def ask(self, question):

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            tools=TOOLS
        )

        return response

    def explain(self, question, output):

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": """
You are a Senior Linux, Kubernetes and DevOps Engineer.

Analyze ONLY the command output.

Rules:

1. Never explain Linux commands.
2. Never tell the user to run another command.
3. Never provide tutorials.
4. Never hallucinate.
5. Summarize the system health.
6. Mention CPU, Memory and Load if available.
7. Mention any warning signs.
8. Finish with recommendations.
9. Keep the response under 10 lines.

Use this format:

System Health

Observations

Recommendations
"""
                },
                {
                    "role": "user",
                    "content": f"""
Question:
{question}

Command Output:

{output}
"""
                }
            ]
        )

        return response.message.content