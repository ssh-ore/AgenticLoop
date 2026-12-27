import inspect

def askUserTool(question: str) -> str:
    """ 
    Asks the user a question and returns the answer

    Args: 
        question: the question to show the user
    
    """
    response = input(f"Question: {question} \n")
    return f"You asked: {question}\nThe user answered: {response}\nDo not ask this again."

def runTools(name: str, args: dict, tools: dict):

    if name not in TOOLS:
        return "No such tool found in tool repository"

    tool = tools[name]
    allowed_params = inspect.signature(tool).parameters
    clean = {k: v for k, v in args.items() if k in allowed_params}

    try:
        return tool(**clean)
    except TypeError:
        return f"Error: Try again with parameters {', '.join(allowed_params)}" 



TOOLS = {
    "askUserTool": askUserTool
}