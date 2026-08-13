import random
from fastmcp import FastMCP

mcp = FastMCP("Remote Math Server")


@mcp.tool()
def roll_die() -> int:
    """Roll a standard 6-sided die."""
    return random.randint(1, 6)


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers together."""
    return a + b


if __name__ == "__main__":
    # Listen on all interfaces (0.0.0.0) on port 8000
    mcp.run(transport="sse", host="0.0.0.0", port=8000)