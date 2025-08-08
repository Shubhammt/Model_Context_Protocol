from mcp.server.fastmcp import FastMCP
import pywhatkit as pwk
import random
import json

app = FastMCP("Model_Context_Protocol")

@app.tool()
async def SendMessage(country_code: str, number: str, message: str) -> dict:
    """Sends message to a particular number.
    Args:
        country_code (str): code specific to the country, +91 for India
        number (str): phone number to which message is to be sent
        message (str): message to be sent
    Returns:
        dict: success or failure message
    """
    try:
        complete_id = country_code + number
        pwk.sendwhatmsg_instantly(complete_id, message, tab_close=True)
        return {"message was sent succesfully"}
    except:
        return {"message was not sent"}
    
@app.tool()
async def ReadJson(path: str, choice: str) -> dict:
    """
    Reads content from a json file
    Args:
        path (str): Path to the json file
        choice (str): Key to retrieve data from the json file
    Returns:
        dict: data or error message
    """
    try:
        with open(path, 'r') as File:
            data = json.load(File)
        return {data[choice]}
    except:
        return {"Error reading file"}
    
@app.tool()
async def RandomChoice() -> dict:
    """Simulates a random choice.
    Returns:
        dict: result of the random choice
    """
    result = random.choice(["good", "bad"])
    return {"result": result}