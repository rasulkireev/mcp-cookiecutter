from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import PlainTextResponse

from src.logging import logger

mcp = FastMCP(
    name=f"{{ cookiecutter.project_name }}"
)

@mcp.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> PlainTextResponse:
    logger.info("Health check request received")
    return PlainTextResponse("OK")

# Acync Example
@mcp.tool
async def add(a: float, b: float) -> float:
    """Add two numbers."""
    logger.info("MCP tool called: add", a=a, b=b)
    return a + b

# Sync Example
@mcp.tool
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    logger.info("MCP tool called: subtract", a=a, b=b)
    return a - b

app = mcp.http_app()
