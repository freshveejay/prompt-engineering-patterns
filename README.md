# Prompt Engineering Patterns

Battle-tested prompt patterns for production AI applications.

## Patterns Included

### 1. Chain of Thought (CoT)
```
Think step by step before answering...
```

### 2. Few-Shot Learning
```
Example 1: Input → Output
Example 2: Input → Output
Now do: Input → ?
```

### 3. Role-Based Prompting
```
You are an expert {role} with {years} of experience...
```

### 4. Structured Output
```
Respond in this exact JSON format:
{"field1": "...", "field2": "..."}
```

### 5. Self-Consistency
Multiple reasoning paths → majority vote

### 6. ReAct Pattern
Think → Act → Observe → Repeat

### 7. Tree of Thoughts
Explore multiple solution branches

## Quick Start

```python
from prompts import PromptTemplate, ChainOfThought

# Simple template
template = PromptTemplate(
    "Summarize this text in {num_sentences} sentences:\n\n{text}"
)
prompt = template.format(num_sentences=3, text="...")

# Chain of thought
cot = ChainOfThought(task="solve math problems")
prompt = cot.build("What is 15% of 340?")
```

## Best Practices

| Do | Don't |
|----|----|
| Be specific | Be vague |
| Give examples | Assume understanding |
| Define output format | Hope for the best |
| Break complex tasks | One giant prompt |
| Test variations | Ship first attempt |

## Prompt Library

See `/prompts` directory for ready-to-use templates:

- `code_review.txt` - Code review assistant
- `data_extraction.txt` - Extract structured data
- `summarization.txt` - Text summarization
- `classification.txt` - Text classification
- `translation.txt` - Translation with context

## License

MIT
