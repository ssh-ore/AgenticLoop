# AgenticLoop

A small task-planning agent that runs locally on [Ollama](https://ollama.com). You give it a task in the terminal, it asks a few clarifying questions, and it drafts a plan listing the sub-agents needed and what each one should do.

This is an early version: it writes the plan, but does not yet create or run the sub-agents.

## Setup

You need Python 3 (developed on 3.15) and Ollama installed and running.

```powershell
git clone https://github.com/ssh-ore/AgenticLoop.git
cd AgenticLoop

python -m venv venv
venv\Scripts\Activate.ps1      # macOS/Linux: source venv/bin/activate
pip install ollama

ollama pull llama3.2:1b
```

## Usage

```
python index.py
```

Enter a prompt when asked. If the model needs more information, it shows a line starting with `Question:`; type your answer and press Enter. The program exits after the model gives its final response.

## How it works

1. `modelLoop` sends the system prompt and your prompt to the model.
2. `callModel` streams the reply to the terminal and collects any tool calls.
3. If there are tool calls, `runTools` runs each one, the results are added to the conversation, and the model is called again.
4. When a reply contains no tool calls, the loop ends.

| File | Contents |
| --- | --- |
| `index.py` | Model list, agent loop, planner prompt and entry point |
| `tools.py` | Tool functions, the `TOOLS` registry and `runTools` |

## Customizing

**Change the model.** `MODEL_LIST` in `index.py` defines three tiers. The planner uses `MEDIUM`; the other two are not used yet.

| Tier | Model |
| --- | --- |
| `HIGH` | `gemma3:4b` |
| `MEDIUM` | `llama3.2:1b` |
| `LOW` | `gemma3:1b` |

The planner needs a model that supports tool calling, which the two `gemma3` models do not. To check another model, run `ollama show <model>` and look for `tools` under Capabilities.

**Add a tool.** Write a function in `tools.py` with type hints and a docstring that describes its arguments, since the model relies on these to know how to call it. Then add it to `TOOLS`:

```python
def readFileTool(path: str) -> str:
    """
    Reads a text file and returns its contents

    Args:
        path: the path of the file to read
    """
    with open(path, encoding="utf-8") as f:
        return f.read()

TOOLS = {
    "askUserTool": askUserTool,
    "readFileTool": readFileTool,
}
```

## Limitations

- Each run handles one prompt, and nothing is saved between runs.
- The three-question limit is only an instruction in the prompt, so a small model may not always follow it.
