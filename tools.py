import anthropic
from dotenv import load_dotenv
import os

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# This is the web search tool definition.
# It tells Claude "you have the ability to search the web."
WEB_SEARCH_TOOL = {
    "type": "web_search_20250305",
    "name": "web_search"
}

def run_agent(system_prompt: str, tools: list, initial_message: str, model: str = "claude-haiku-4-5-20251001", max_tokens: int = 4000) -> str:
    """
    Generic agent runner. Now accepts custom model and max_tokens
    so different agents can have different power levels ese.
    """
    messages = [{"role": "user", "content": initial_message}]

    while True:
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_prompt,
            tools=tools,
            messages=messages
        )

        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return ""

        for block in response.content:
            if block.type == "tool_use":
                print(f"  🔍 Searching: {block.input.get('query', '')}")