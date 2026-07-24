import ollama

from models.schemas import TOOLS
from prompts.system_prompt import SYSTEM_PROMPT


class DevOpsAgent:

    def __init__(self, model="qwen2.5:0.5b"):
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
You are a Senior DevOps Engineer.

Analyze ONLY the command output.

Rules:

- Never hallucinate.
- Mention problems.
- Mention healthy resources.
- Suggest practical fixes.
- Keep answers short.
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