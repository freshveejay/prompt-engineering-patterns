"""
Prompt Engineering Patterns
Reusable prompt templates and patterns for production AI
"""

from typing import List, Dict
from dataclasses import dataclass
import json


@dataclass
class PromptTemplate:
    """Simple string template with variable substitution"""

    template: str

    def format(self, **kwargs) -> str:
        return self.template.format(**kwargs)


class ChainOfThought:
    """Chain of Thought prompting pattern"""

    def __init__(self, task: str, examples: List[Dict] = None):
        self.task = task
        self.examples = examples or []

    def build(self, query: str) -> str:
        prompt = f"You are an expert at {self.task}.\n\n"

        if self.examples:
            prompt += "Here are some examples:\n\n"
            for ex in self.examples:
                prompt += f"Question: {ex['question']}\n"
                prompt += f"Thinking: {ex['thinking']}\n"
                prompt += f"Answer: {ex['answer']}\n\n"

        prompt += "Now solve this problem. Think step by step.\n\n"
        prompt += f"Question: {query}\n"
        prompt += "Thinking:"

        return prompt


class FewShotPrompt:
    """Few-shot learning prompt pattern"""

    def __init__(self, instruction: str, examples: List[Dict]):
        self.instruction = instruction
        self.examples = examples

    def build(self, input_text: str) -> str:
        prompt = f"{self.instruction}\n\n"

        for ex in self.examples:
            prompt += f"Input: {ex['input']}\n"
            prompt += f"Output: {ex['output']}\n\n"

        prompt += f"Input: {input_text}\n"
        prompt += "Output:"

        return prompt


class StructuredOutput:
    """Force structured JSON output"""

    def __init__(self, schema: Dict, task: str):
        self.schema = schema
        self.task = task

    def build(self, input_text: str) -> str:
        schema_str = json.dumps(self.schema, indent=2)

        return f"""You are a data extraction assistant.

Task: {self.task}

You MUST respond with valid JSON matching this exact schema:
{schema_str}

Input:
{input_text}

JSON Output:"""


class RolePrompt:
    """Role-based prompting pattern"""

    def __init__(
        self,
        role: str,
        expertise: str,
        personality: str = "professional and helpful",
        constraints: List[str] = None,
    ):
        self.role = role
        self.expertise = expertise
        self.personality = personality
        self.constraints = constraints or []

    def build(self, query: str) -> str:
        prompt = f"""You are a {self.role} with deep expertise in {self.expertise}.

Your communication style is {self.personality}.
"""

        if self.constraints:
            prompt += "\nConstraints:\n"
            for c in self.constraints:
                prompt += f"- {c}\n"

        prompt += f"\nUser query: {query}"

        return prompt


class ReActPrompt:
    """ReAct (Reasoning + Acting) pattern"""

    TEMPLATE = """You are an AI assistant that solves problems using tools.

Available tools:
{tools}

Use this format:
Thought: Think about what to do
Action: tool_name(args)
Observation: [tool result will appear here]
... (repeat as needed)
Thought: I have enough information
Final Answer: [your response]

Question: {question}

Thought:"""

    def __init__(self, tools: List[Dict]):
        self.tools = tools

    def build(self, question: str) -> str:
        tools_str = "\n".join(
            [f"- {t['name']}: {t['description']}" for t in self.tools]
        )

        return self.TEMPLATE.format(tools=tools_str, question=question)


# Pre-built templates
SUMMARIZE = PromptTemplate(
    """Summarize the following text in {num_sentences} sentences.
Focus on the key points and main ideas.

Text:
{text}

Summary:"""
)

CLASSIFY = PromptTemplate(
    """Classify the following text into one of these categories: {categories}

Text: {text}

Respond with only the category name."""
)

EXTRACT_ENTITIES = StructuredOutput(
    schema={
        "entities": [
            {
                "name": "string",
                "type": "person|organization|location",
                "context": "string",
            }
        ]
    },
    task="Extract named entities from text",
)


if __name__ == "__main__":
    # Example usage

    # Chain of thought
    cot = ChainOfThought(
        task="solving math word problems",
        examples=[
            {
                "question": "If a train travels 60 mph for 2 hours, how far does it go?",
                "thinking": "Distance = speed × time. Speed is 60 mph, time is 2 hours.",
                "answer": "120 miles",
            }
        ],
    )
    print(cot.build("A car travels at 45 mph for 3 hours. How far does it go?"))

    print("\n" + "=" * 50 + "\n")

    # Few-shot
    few_shot = FewShotPrompt(
        instruction="Classify the sentiment as positive, negative, or neutral.",
        examples=[
            {"input": "I love this product!", "output": "positive"},
            {"input": "Terrible experience.", "output": "negative"},
            {"input": "It arrived on time.", "output": "neutral"},
        ],
    )
    print(few_shot.build("Best purchase I've ever made!"))
