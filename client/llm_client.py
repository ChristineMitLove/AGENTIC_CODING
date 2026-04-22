import openai
from typing import Any, AsyncGenerator
import asyncio
from openai import AsyncOpenAI
import os
from client.response import TextDelta, TokenUsage, StreamEvent, EventType
class LLMClient:
    def __init__(self) -> None:
        self._client: AsyncOpenAI | None = None
        
    def get_client(self) -> AsyncOpenAI:
        if self._client is None:
            self._client = AsyncOpenAI(
                api_key = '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',
                base_url = 'https://openrouter.ai/api/v1'
            )
        return self._client
    
    async def close(self) -> None:
        if self._client:
            await self._client.close()
            self._client = None

    async def chat_completion(
        self,
        messages: list[dict[str, Any]],
        stream: bool = True,
    ):
    # ) -> AsyncGenerator[StreamEvent, None]:
        client = self.get_client()
        
        kwargs = {
            'model':  "inclusionai/ling-2.6-flash:free",
            'messages':  messages,
            "stream": stream
        }
        if stream:
            await self._stream_response()
        else:
            event = await self._non_stream_response(client, kwargs)
            # yield event
            
        # return 
            
    async def _stream_response(self):
        pass
        
    async def _non_stream_response(
        self,
        client: openai.AsyncOpenAI,
        kwargs: dict[str, Any]
    ):
    # ) -> StreamEvent:
        response = await client.chat.completions.create(**kwargs)
        choice = response.choices[0]
        print(response)
        message = choice.message
        text_delta = None
        
        # if message.content:
        #     text_delta = TextDelta(content = message.content)

        # usage = None
        # if response.usage:
        #     usage = TokenUsage(
        #         prompt_tokens = response.usage.prompt_tokens,
        #         completion_tokens = response.usage.completion_tokens,
        #         total_tokens = response.usage.total_usage,
        #         cached_tokens = response.usage.prompt_tokens_details.cached_tokens
        #     )
            
        # return StreamEvent(
        #     type = EventType.MESSAGE_COMPLETE,
        #     text_delta = text_delta,
        #     finish_reason = choice.finish_reason,
        #     usage = usage
        # )