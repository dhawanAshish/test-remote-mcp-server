import random
from fastmcp import FastMCP
import json

mcp= FastMCP(name ="Simple Calculator Remote Server")


@mcp.tool
def roll_dice(n_dice: int)->list[int]:
    """ Roll n_dice 6-sided dice and return the results as a list."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: float, b:float)->float:
    """ Return the sum of two numbers."""
    return a + b

# Resource: Server information
@mcp.resource("info: //server")
def server_info() -> str:
    """ Get information about this server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0",
        "description": "A basic MCP server with math tools",
        "tools": [
            "add",
            "random_number"
        ],
        "author": "Your Name"
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)