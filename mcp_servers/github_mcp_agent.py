import asyncio 
import os
import sys
from pathlib import Path
import logging
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from app.core.llm import get_llm
from app.core.config import settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger=logging.getLogger(__name__)
 
async def main():
    github_token=os.environ.get("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not github_token:
        raise RuntimeError("GitHub token not found in environment")

    client=MultiServerMCPClient(
        {
            "github":{
                "transport":"stdio",
                "command":"docker",
                "args":[
                    "run",
                    "-i",
                    "--rm",
                    "--read-only",
                    "-e",
                    "GITHUB_PERSONAL_ACCESS_TOKEN",
                    "-e",
                    "GITHUB_READ_ONLY=1",
                    "ghcr.io/github/github-mcp-server"
                ],
                "env":{
                    "GITHUB_PERSONAL_ACCESS_TOKEN":github_token
                },
            }
        }
    )


    max_retires=3

    for attempt in range(1,max_retires+1):
        try:
            logger.info("Attempt %s to load GitHub tools",attempt)
            all_tools=await asyncio.wait_for(
                client.get_tools(),
                timeout=30
            )
            READ_ONLY_TOOLS = {
                  "search_repositories",
                  "get_file_contents",
                  "list_commits",
                  "get_issue",
            }

            WRITE_TOOLS = {
                  "create_issue",
                  "push_files",
                  "create_pull_request",
            }

            ALLOWED_TOOLS = READ_ONLY_TOOLS

            tools=[
                tool for tool in all_tools
                if tool.name in ALLOWED_TOOLS
            ]
            
            logger.info("loaded %s Github mcp tools",len(tools))
            logger.info("Allowed tools:%s",[tool.name for tool in tools])
            break

        except asyncio.TimeoutError:
            logger.warning("Tool loading timeout on attempt %s",attempt)

        except Exception:
            logger.exception("Tool loading failed on attempt %s",attempt)

        if attempt<max_retires:
            await asyncio.sleep(2**(attempt-1))

    else:
        logger.error("Github MCP failed after %s attempts",max_retires)
        return

    agent=create_agent(
        model=get_llm(),
        tools=tools,
        system_prompt="""
You are a research agent.
Before executing  a complex task:
1.Break the task into clear steps.
2.Identiy which tools are required.
3.Execute the steps in order.
4.Verify tool results.
5.Provide a final answer based on verified results.

Do not invent information.
"""
    )

    response=await agent.ainvoke(
        {
        "messages":[
            {
                "role":"user",
"content": """
Research the repository LangGraph.

Follow this plan:
1. Search GitHub for the LangGraph repository.
2. Verify the repository name and owner.
3. Extract the description, language, URL and star count.
4. Present the findings clearly.

Show your plan before executing the tools.
"""         }
        ]
        }
    )

    print('\n--Agent Responnse----')

    for message in response['messages']:
        print(f"Message type:{type(message).__name__}")
        print(f"Content:{message.content}")

        if hasattr(message,"tool_calls") and message.tool_calls:
            
            print("tool_call")
            for tool_call in message.tool_calls:
                print(tool_call)

        if message.type=='tool':
            print("tool executionn result:")
            print(message.content)


if __name__=="__main__":
    asyncio.run(main())




