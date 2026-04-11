#!/usr/bin/env python3
import asyncio
import os
import sys
sys.path.insert(0, '/Users/devender/AI/code/poc_github/PoC')

from weather_client import create_graph
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_weather():
    # Set environment variables
    os.environ["OPENWEATHERMAP_API_KEY"] = "130801c80a0cf275ac87efd0df722fe8"
    os.environ["GOOGLE_GEMINI_API_KEY"] = "AIzaSyC56mnnxwfxdEC0JB_D1TsqhkfHaEvRb8w"

    # MCP server launch config
    server_params = StdioServerParameters(
        command="/usr/local/bin/python3.11",
        args=["weather_server.py"],
        env={
            "OPENWEATHERMAP_API_KEY": os.getenv("OPENWEATHERMAP_API_KEY", ""),
            "PATH": os.getenv("PATH", ""),
            "PYTHONPATH": os.getenv("PYTHONPATH", "")
        }
    )

    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                print("✅ MCP server initialized successfully")

                agent = await create_graph(session)
                print("✅ LangGraph agent created successfully")

                # Test weather query
                test_query = "What's the weather in London?"
                print(f"🤖 Testing query: {test_query}")

                response = await agent.ainvoke(
                    {"messages": test_query},
                    config={"configurable": {"thread_id": "test-session"}}
                )

                print("🎉 Response received!")
                print("AI:", response["messages"][-1].content)

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_weather())