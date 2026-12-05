import os
from hmac import compare_digest


class RequireBearerToken:
    def __init__(self, app):
        self.app = app
        self.authorization = b"Bearer " + os.environ["VLLM_API_KEY"].encode()

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and not any(
            name == b"authorization" and compare_digest(value, self.authorization)
            for name, value in scope["headers"]
        ):
            await send({
                "type": "http.response.start",
                "status": 401,
                "headers": [(b"content-type", b"application/json")],
            })
            await send({"type": "http.response.body", "body": b'{"error":"Unauthorized"}'})
            return
        await self.app(scope, receive, send)
