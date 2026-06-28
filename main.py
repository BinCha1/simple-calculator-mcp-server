from fastmcp import FastMCP
import random
import json

#create  the fastmcp server instance
mcp = FastMCP("Simple Calculator Server")

#Tool : Add two number
@mcp.tool
def add(a:int, b:int) -> int:
    """Add two numbers.

    Args:
        a (int): The first number.
        b (int): The second number.


    Returns:
        The sum of a and b.
    
    """
    return a + b


# Tool : Generate a random number
@mcp.tool
def random_number(min_val:int=1, max_val:int=100) -> int:
    """Generate a random number within a range.

    Args:
        min_val (int): The minimum value (default: 1).
        max_val (int): The maximum value (default: 100).

    Returns:
        A random integer between min_val and max_val.
    """
    return random.randint(min_val, max_val)



#Resource : Server information
@mcp.resource("info://server")
def server_info() -> str:
    """ Get information about this server. """
    
    info={
        "name":"Simple Calculator Server",
        "Version":"1.0.0",
        "Description":"A basic MCP server with math tools and random number generation.",
        "tools":[
            "add",
            "random_number"
        ],
        "authors":
            "BinishaChapagain"
        
    }
    return json.dumps(info, indent=2)

#start the server
if __name__ == "__main__":
    
    mcp.run(transport="http", host="0.0.0.0", port=8000)