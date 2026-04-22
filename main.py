from client.llm_client import LLMClient
import asyncio

async def main():
    client = LLMClient()
    messages = [{"role": "user","content": "wie geht's dir"}]
    response =await client.chat_completion(messages, False)
    # async for event in client.chat_completion(messages, False):
    #     print(event)
    print(response)
    
if __name__ == '__main__':
    asyncio.run(main())