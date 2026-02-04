from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("sample-fastmcp")

# Define a simple tool
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers and return the result
    """
    return a + b

# Define another tool
@mcp.tool()
def greet(name: str) -> str:
    """
    Greet a user
    """
    return f"Hello, {name}! Welcome to FastMCP 🚀"


if __name__ == "__main__":
    # http://127.0.0.1:8000/mcp 
    # fastmcp run test.py:mcp --transport http --port 8000
    mcp.run() 
    # mcp.run(transport="http", host="127.0.0.1", port=8000, path="/mcp")
