from mcp.server.fastmcp import FastMCP

mcp=FastMCP(
    "BasicHTTPServer",
    host="127.0.0.1",
    port=8000
)

@mcp.tool()
def add_numbers(a:int,b:int)->int:
    """Add two numbers"""
    return a+b


@mcp.tool()
def get_project_info()->str:
    "Return project information"
    return "AI Research Assitant"

if __name__=="__main__":
    mcp.run(transport="streamable-http")

    