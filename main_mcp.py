import asyncio
import requests  # type: ignore
from fastmcp import FastMCP, Client

from api.autostock import app
from api.news import mcp as news_mcp
from api.saying import mcp as saying_mcp
from api.tool import mcp as tool_mcp # as是Python中的一个关键字，用于给导入的模块或函数起一个别名，避免命名冲突或简化使用。在这里，tool_mcp 是从 api.tool 模块中导入的 FastMCP 实例的别名。

mcp = FastMCP.from_fastapi(app=app) # 创建 FastMCP 实例，并将 FastAPI 应用传入

async def setup():
    await mcp.import_server(news_mcp, prefix="")# 将 news_mcp 导入 MCP 服务器，设置前缀为空字符串
    await mcp.import_server(saying_mcp, prefix="")
    await mcp.import_server(tool_mcp, prefix="")# 将 tool_mcp 导入 MCP 服务器，设置前缀为空字符串

async def test_filtering():# 测试工具过滤功能
    async with Client(mcp) as client:# 创建 MCP 客户端，并连接到 MCP 服务器
        tools = await client.list_tools()
        print("Available tools:", [t.name for t in tools])
        print("Available tools:", [t for t in tools])

if __name__ == "__main__":
    asyncio.run(setup())
    asyncio.run(test_filtering())
    mcp.run(transport="sse", port=8900)# 启动 MCP 服务器，使用 SSE 作为通信方式，监听 8900 端口
