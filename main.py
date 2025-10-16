from fastapi import FastAPI, Request
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolCallRequest

app = FastAPI()
mcp = FastMCP(app)


@mcp.tool(name="get_mock_items", description="Returns a list of mock items")
async def get_mock_items(_: ToolCallRequest) -> dict:
    return {
        "items": [
            {"id": 1, "name": "Mock Item A"},
            {"id": 2, "name": "Mock Item B"}
        ]
    }
