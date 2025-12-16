import asyncio
import json
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    with open("mcp_config.json") as f:
        servers = json.load(f)

    client = MultiServerMCPClient(servers)
    
    async with client.session("weather") as session:
        result = await session.call_tool(
            "get_forecast",
            {"latitude": 40.7128, "longitude": -74.006}
        )
        
        print(result)

asyncio.run(main())
