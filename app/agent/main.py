from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent, tool
from strands.models import BedrockModel

app = BedrockAgentCoreApp()

MODEL_ID = "anthropic.claude-3-haiku-20240307-v1:0"


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@app.entrypoint
def invoke(payload, context):
    prompt = payload.get("prompt") if isinstance(payload, dict) else None
    if not isinstance(prompt, str) or not prompt.strip():
        return {"error": "Provide a non-empty string in 'prompt'."}

    agent = Agent(
        model=BedrockModel(model_id=MODEL_ID),
        system_prompt="You are a helpful assistant. Use tools when appropriate.",
        tools=[add_numbers],
    )
    return {"result": str(agent(prompt))}


if __name__ == "__main__":
    app.run()
