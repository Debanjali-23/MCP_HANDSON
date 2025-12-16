from typing import Any, Union
import httpx
from mcp.server.fastmcp import FastMCP
import asyncio
import json

mcp = FastMCP("weather")

NWS_API_URL = "https://api.weather.gov/"

USER_AGENT = "weather-mcp/1.0"

async def fetch_weather_data(url: str) -> Union[dict[str, Any], None]:
    """Fetch weather data from NWS API"""
    try:
        headers= {
            "User-Agent": USER_AGENT,
            "Accept": "application/json"
        }
    
        async with httpx.AsyncClient() as client:
            response = await client.get(
            url=url,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        print(f"Error fetching data from NWS API: {e}")
        return None
    except httpx.RequestError as e:
        print(f"Error making request to NWS API: {e}")
        return None
    

@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> str:

    points_url = f"{NWS_API_URL}/points/{latitude},{longitude}"
    points_data = await fetch_weather_data(points_url)

    if not points_data:
        return "Unable to fetch forecast data for this location"
    
    forecast_url = points_data["properties"]["forecast"]
    forecast_data = await fetch_weather_data(forecast_url)

    if not forecast_data:
        return "Unable to fetch detailed forecast."
    
    return json.dumps(forecast_data)

if __name__ == "__main__":
    mcp.run()  