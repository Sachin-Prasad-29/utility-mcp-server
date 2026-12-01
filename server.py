
import os
from typing import Literal

from fastmcp import FastMCP

mcp = FastMCP("Utility MCP Server")


# Mock product catalogue
PRODUCTS = [
    {
        "id": 1,
        "name": "MacBook Pro",
        "category": "Laptop",
        "price": 1999.0,
        "brand": "Apple",
    },
    {
        "id": 2,
        "name": "ThinkPad X1 Carbon",
        "category": "Laptop",
        "price": 1499.0,
        "brand": "Lenovo",
    },
    {
        "id": 3,
        "name": "iPhone 17",
        "category": "Mobile",
        "price": 899.0,
        "brand": "Apple",
    },
    {
        "id": 4,
        "name": "Samsung Galaxy S25",
        "category": "Mobile",
        "price": 799.0,
        "brand": "Samsung",
    },
]


# TOOL 1: Get weather information
@mcp.tool()
def get_weather(city: str) -> dict:
    """
    Get mock weather information for a given city.

    Args:
        city: Name of the city.
    """
    weather_data = {
        "Bangalore": {
            "temperature": 28,
            "humidity": 65,
            "condition": "Cloudy",
        },
        "Mumbai": {
            "temperature": 32,
            "humidity": 78,
            "condition": "Sunny",
        },
        "Delhi": {
            "temperature": 25,
            "humidity": 45,
            "condition": "Clear",
        },
        "Raipur": {
            "temperature": 30,
            "humidity": 60,
            "condition": "Partly Cloudy",
        },
    }

    result = weather_data.get(city)

    if not result:
        return {
            "success": False,
            "message": f"No weather data available for {city}",
        }

    return {
        "success": True,
        "city": city,
        **result,
    }


# TOOL 2: Calculator
@mcp.tool()
def calculate(
    a: float,
    b: float,
    operation: Literal["add", "subtract", "multiply", "divide"],
) -> dict:
    """
    Perform a mathematical calculation between two numbers.

    Args:
        a: First number.
        b: Second number.
        operation: Mathematical operation to perform.
    """
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return {
                "success": False,
                "message": "Cannot divide by zero",
            }
        result = a / b

    return {
        "success": True,
        "operation": operation,
        "a": a,
        "b": b,
        "result": result,
    }


# TOOL 3: Search products
@mcp.tool()
def search_products(
    query: str,
    category: str | None = None,
) -> dict:
    """
    Search the product catalogue by name or brand.

    Optionally filter products by category.

    Args:
        query: Product name or brand to search for.
        category: Optional category filter, such as Laptop or Mobile.
    """
    results = [
        product
        for product in PRODUCTS
        if (
            query.lower() in product["name"].lower()
            or query.lower() in product["brand"].lower()
        )
        and (
            category is None
            or category.lower() == product["category"].lower()
        )
    ]

    return {
        "success": True,
        "total": len(results),
        "products": results,
    }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=port,
    )
