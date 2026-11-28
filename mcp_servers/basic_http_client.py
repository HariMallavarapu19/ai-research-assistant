import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

async def main():
    async with streamable_http_client(
         "http://127.0.0.1:8000/mcp" 
    ) as (read,write,get_session_id):
        async with ClientSession(read,write) as session:
            await session.initialize()
            tools=await session.list_tools()
            print('\nAvailable Tools')
            print(tools)

            result=await session.call_tool(
                "add_numbers",
                arguments={
                    "a":25,
                    "b":17
                }
            )

            print("\nTool result")
            print(result)


if __name__=="__main__":
    asyncio.run(main())