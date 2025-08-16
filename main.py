from fastmcp import FastMCP
import yfinance as yf

mcp = FastMCP("yfinance MCP Server")


@mcp.tool
def get_current_stock_price(ticker: str) -> float:
    """
    Get the current stock price for a given ticker symbol.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        float: The current stock price or 0.0 if not found.
    """

    data = yf.Ticker(ticker)
    return data.fast_info.get("last_price", 0.0)


@mcp.tool
def get_stock_history(ticker: str, period: str = "1mo") -> dict:
    """
    Get the historical stock prices for a given ticker symbol.

    Args:
        ticker (str): The stock ticker symbol.
        period (str): The time period for the historical data (e.g., "1mo", "1y").

    Returns:
        dict: A dictionary containing the historical stock prices.
    """

    data = yf.Ticker(ticker)
    hist = data.history(period=period)
    return hist.to_dict(orient="index")


@mcp.tool
def get_company_info(ticker: str) -> dict:
    """
    Get company information for a given ticker symbol.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing company information.
    """

    data = yf.Ticker(ticker)
    return data.info


if __name__ == "__main__":
    mcp.run()
