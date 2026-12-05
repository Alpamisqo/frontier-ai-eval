import unittest
from unittest.mock import AsyncMock, patch

from deployment.vllm_auth import RequireBearerToken


class VllmAuthTest(unittest.IsolatedAsyncioTestCase):
    async def test_blocks_unprotected_vllm_routes_without_a_key(self):
        app = AsyncMock()
        send = AsyncMock()
        with patch.dict("os.environ", {"VLLM_API_KEY": "test-key"}):
            middleware = RequireBearerToken(app)
        scope = {"type": "http", "path": "/invocations", "headers": []}

        await middleware(scope, None, send)
        app.assert_not_awaited()
        self.assertEqual(send.await_args_list[0].args[0]["status"], 401)

        send.reset_mock()
        scope["headers"] = [(b"authorization", b"Bearer test-key")]
        await middleware(scope, None, send)
        app.assert_awaited_once_with(scope, None, send)
        send.assert_not_awaited()
