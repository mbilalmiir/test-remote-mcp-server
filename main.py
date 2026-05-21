from fastmcp import FastMCP
import random
import json

# Create the fastmcp instance
mcp = FastMCP("Simple Calculator Server")

# Tool: Add two numbers
@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers.
    
    Args:
        a: The first number.
        b: The second number.
    
    Returns:
        int: The sum of a and b.
    """
    return a + b

# Tool: Generate a random number
@mcp.tool
def random_number(min_value: int = 1, max_value: int = 100) -> int:
    """Generate a random number between min_value and max_value.
    
    Args:
        min_value: The minimum value (inclusive).
        max_value: The maximum value (inclusive).
    
    Returns:
        int: A random number between min_value and max_value.
    """
    return random.randint(min_value, max_value)

# Resources Server Information
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about the server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0",
        "description": "A simple server with math tools",
        "tools": ["add", "random_number"],
        "author": "Your Name"
    }
    return json.dumps(info, indent= 2)

# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    # mcp.run()