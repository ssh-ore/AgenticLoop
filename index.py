from ollama import chat, ChatResponse
from tools import TOOLS, runTools


MODEL_LIST = {
    "HIGH": "gemma3:4b",
    "MEDIUM": "llama3.2:1b",
    "LOW": "gemma3:1b",
}


def callModel(messages: list, model: str, tools: list) -> tuple[str, list]:

    response: ChatResponse = chat(
        model,
        messages,
        tools=tools,
        stream=True
    )

    content, tools_called = "", []

    for chunk in response:
        print(chunk.message.content, end="", flush=True)
        content += chunk.message.content

        if chunk.message.tool_calls:
            tools_called.extend(chunk.message.tool_calls)

    return content, tools_called


def modelLoop(model: str, model_desc: str, prompt: str, tools: list) -> str:

    messages = [
        {
            "role": "system",
            "content": model_desc
        },
        {
            "role": "user",
            "content": prompt
        }
    ]


    while True:

        content, tools_called = callModel(messages, model, tools)

        if len(tools_called) <= 0:
            return content


        messages.append({
            "role": "assistant",
            "content": content,
            "tool_calls": tools_called
        })

        for call in tools_called:
            messages.append({
                "role": "tool",
                "tool_name": call.function.name, 
                "content": runTools(call.function.name, call.function.arguments, TOOLS)
            })

prompt: str = input("Hello!, enter your prompt below: \n")

modelLoop(
    MODEL_LIST["MEDIUM"],
    """
    You are a task planner. You do not write code.
    To ask the user something, call askUserTool with one argument: question.
    Ask one question at a time, and at most 3 in total.
    If a tool call fails, call it again correctly. Never discuss the error.
    When you have enough information, list the sub agents needed and each one's tasks.
    If the user asks a simple question, just answer it.
    """,
    prompt,
    list(TOOLS.values())
)