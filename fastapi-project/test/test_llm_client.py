import asyncio
from src import llm_client


class DummyResp:
    def __init__(self, data):
        self._data = data

    def raise_for_status(self):
        return None

    def json(self):
        return self._data


class DummyAsyncClient:
    def __init__(self, response_data):
        self._response_data = response_data

    async def post(self, *args, **kwargs):
        return DummyResp(self._response_data)

    async def aclose(self):
        return None


class DummySyncClient:
    def __init__(self, response_data):
        self._response_data = response_data

    def post(self, *args, **kwargs):
        return DummyResp(self._response_data)

    def close(self):
        return None


async def test_async_generate():
    data = {"choices": [{"message": {"content": "hello async"}}]}
    c = llm_client.LLMClient(api_key="x")
    c._client = DummyAsyncClient(data)
    out = await c.generate("hi")
    assert out == "hello async"
    await c.close()


def test_sync_generate():
    data = {"choices": [{"message": {"content": "hello sync"}}]}
    c = llm_client.SyncLLMClient(api_key="x")
    c._client = DummySyncClient(data)
    out = c.generate("hi")
    assert out == "hello sync"
    c.close()


if __name__ == "__main__":
    asyncio.run(test_async_generate())
    test_sync_generate()
