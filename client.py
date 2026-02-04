import asyncio
from fastmcp import AutoAgent, Client, 

async def main():
    print(">>>>>>>>>>>>>>>>>>.")
    client = Client("http://127.0.0.1:8000/mcp")
    async with client:
        # Test tools
        tools = await client.list_tools()    
        for tool in tools:
            print(f"Description: {tool.__doc__}")
            print(tool)
            print("-", tool.name)
            print("-", tool.description)
            print("-", tool.inputSchema)

        result_add = await client.call_tool("add_numbers", {"a": 5, "b": 7})
        print("5 + 7 =", result_add.structured_content["result"])

        result_greet = await client.call_tool("greet", {"name": "Alice"})
        print(result_greet.structured_content["result"])

        agent = AutoAgent(client)



        user_input = "Add 10 and 20"
        result_obj = await agent.run(user_input)

        # Fetch structured result
        if not result_obj.is_error:
            print("AI selected tool result:", result_obj.structured_content["result"])

asyncio.run(main())