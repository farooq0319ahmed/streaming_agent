# code name: -> Streaming with OpenRouter | OpenAI Agent-SDK
import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled
from openai.types.responses import ResponseTextDeltaEvent
import rich
# ---------------------------------------------
load_dotenv()
set_tracing_disabled(disabled=True)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
# ---------------------------------------------
client = AsyncOpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)

agent = Agent(
    name="my agent",
    instructions="you are a helpful assistant",
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-r1:free", openai_client=client),
)
# ---------------------------------------------
async def main():
    result = Runner.run_streamed(agent, "hi")

    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            rich.print(event.data.delta, end="", flush=True)
# ---------------------------------------------
asyncio.run(main())