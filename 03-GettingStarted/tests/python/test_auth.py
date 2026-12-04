"""An ephemeral JWKS issuer fixture, never a production authentication bypass."""

from datetime import datetime, timedelta, timezone
from http.client import HTTPConnection
import json
from urllib.parse import urlparse

from cryptography.hazmat.primitives.asymmetric import rsa
import httpx2
import jwt
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from mcp.server.auth.settings import AuthSettings
from mcp.types import ElicitResult
import pytest
from pydantic import AnyHttpUrl
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route

from conftest import VERSION, discover, response_json, wire_request
from mrtr_fixture import create_server, security

AUTH_ROOTS = [
    ("11-simple-auth/code/basic/python", "mcp:read"),
    ("11-simple-auth/solution/python", "Admin.Write"),
]


@pytest.fixture
def issuer(serve):
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public = jwt.algorithms.RSAAlgorithm.to_jwk(private.public_key(), as_dict=True)
    public.update({"kid": "test-key", "alg": "RS256", "use": "sig"})

    async def jwks(request):
        return JSONResponse({"keys": [public]})

    app = Starlette(routes=[Route("/jwks", jwks)])
    with serve(app) as url:
        def token(resource, scope, **overrides):
            now = datetime.now(timezone.utc)
            claims = {
                "iss": url + "/", "aud": resource, "sub": "alice", "client_id": "test-client",
                "scope": scope, "iat": now, "exp": now + timedelta(minutes=5),
            }
            claims.update(overrides)
            return jwt.encode(claims, private, algorithm="RS256", headers={"kid": "test-key"})
        yield url, token


@pytest.mark.anyio
@pytest.mark.parametrize("root,scope", AUTH_ROOTS, ids=[row[0] for row in AUTH_ROOTS])
async def test_auth_http_contract(sample, serve, issuer, root, scope):
    module = sample(root)
    issuer_url, mint = issuer

    def factory(url):
        server = module.create_server(issuer_url + "/", url + "/mcp", issuer_url + "/jwks")
        return server.streamable_http_app(
            stateless_http=True, transport_security=module.security, host="127.0.0.1",
        )

    with serve(factory=factory) as url:
        resource = url + "/mcp"
        headers = {
            "Accept": "application/json, text/event-stream", "Mcp-Method": "server/discover",
            "MCP-Protocol-Version": VERSION,
        }
        metadata = httpx2.get(url + "/.well-known/oauth-protected-resource/mcp")
        assert metadata.status_code == 200
        assert metadata.json()["resource"] == resource
        assert metadata.json()["authorization_servers"] == [issuer_url + "/"]
        assert scope in metadata.json()["scopes_supported"]
        for authorization in [
            None, "Bearer", "Basic abc", "Bearer malformed", "Bearer a b",
            "Bearer " + mint(resource, scope, iss="https://wrong.example/"),
            "Bearer " + mint("https://other.example/mcp", scope),
            "Bearer " + mint(resource, scope, exp=datetime.now(timezone.utc) - timedelta(seconds=1)),
        ]:
            response = httpx2.post(
                resource, json=wire_request("server/discover"),
                headers={**headers, **({"Authorization": authorization} if authorization is not None else {})},
            )
            assert response.status_code == 401, response.text
            assert "resource_metadata=" in response.headers["www-authenticate"]
        connection = HTTPConnection(urlparse(url).hostname, urlparse(url).port, timeout=10)
        try:
            connection.request(
                "POST", "/mcp", body=json.dumps(wire_request("server/discover")),
                headers={**headers, "Content-Type": "application/json", "Authorization": "Bearer "},
            )
            response = connection.getresponse()
            assert response.status == 401
            response.read()
        finally:
            connection.close()
        token = mint(resource, scope)
        head, payload, signature = token.split(".")
        altered = head + "." + payload + "." + ("A" if signature[0] != "A" else "B") + signature[1:]
        assert httpx2.post(
            resource, json=wire_request("server/discover"),
            headers={**headers, "Authorization": "Bearer " + altered},
        ).status_code == 401
        for invalid_scope in ["", scope + ".extra", "prefix." + scope]:
            response = httpx2.post(
                resource, json=wire_request("server/discover"),
                headers={**headers, "Authorization": "Bearer " + mint(resource, invalid_scope)},
            )
            assert response.status_code == 403
        signed = mint(resource, scope)
        async with httpx2.AsyncClient(
            headers={"Authorization": f"Bearer {signed}"}, timeout=httpx2.Timeout(30, read=30),
        ) as http:
            async with Client(streamable_http_client(resource, http_client=http), mode=VERSION) as client:
                discovery = await discover(client)
                assert VERSION in discovery.supported_versions
                assert discovery.result_type == "complete"
                assert [tool.name for tool in (await client.list_tools()).tools] == ["get_time"]
                result = await client.call_tool("get_time", {})
                assert not result.is_error
                assert datetime.fromisoformat(result.structured_content["current_time"]).utcoffset() == timedelta(0)
        for extra in [{"Host": "attacker.example"}, {"Origin": "https://attacker.example"}]:
            response = httpx2.post(
                resource, json=wire_request("server/discover"),
                headers={**headers, "Authorization": f"Bearer {signed}", **extra},
            )
            assert response.status_code in {400, 403, 421}
        response = httpx2.post(
            resource, json=wire_request("tools/list", version="1900-01-01"),
            headers={
                **headers, "Mcp-Method": "tools/list", "Authorization": f"Bearer {signed}",
                "MCP-Protocol-Version": "1900-01-01",
            },
        )
        assert response.status_code == 400
        assert response_json(response)["error"]["code"] == -32022


def test_jwt_lab_is_signed_and_resource_bound(sample):
    lab = sample("11-simple-auth/code/jwt-lab/python", "lab.py")
    claims = lab.demonstrate()
    assert claims["aud"] == lab.RESOURCE
    assert claims["iss"] == lab.ISSUER
    assert claims["exp"] > claims["iat"]


def test_http_mrtr_state_is_bound_to_authenticated_subject(sample, serve, issuer):
    verifier = sample("11-simple-auth/solution/python", "util.py").JWTVerifier
    issuer_url, mint = issuer

    def factory(url):
        resource = url + "/mcp"
        server = create_server(
            token_verifier=verifier(issuer_url + "/", resource, issuer_url + "/jwks"),
            auth=AuthSettings(
                issuer_url=AnyHttpUrl(issuer_url + "/"),
                resource_server_url=AnyHttpUrl(resource),
                required_scopes=["mcp:read"], validate_token_resource=True,
            ),
        )
        return server.streamable_http_app(
            stateless_http=True, transport_security=security, host="127.0.0.1",
        )

    with serve(factory=factory) as url:
        resource = url + "/mcp"
        original = wire_request("tools/call", params={
            "name": "record", "arguments": {"value": "approved entry"},
        })
        original["params"]["_meta"]["io.modelcontextprotocol/clientCapabilities"] = {"elicitation": {"form": {}}}
        headers = {
            "Accept": "application/json, text/event-stream", "MCP-Protocol-Version": VERSION,
            "Mcp-Method": "tools/call", "Mcp-Name": "record",
        }
        alice = mint(resource, "mcp:read", sub="alice")
        bob = mint(resource, "mcp:read", sub="bob")
        pending = response_json(httpx2.post(
            resource, json=original, headers={**headers, "Authorization": "Bearer " + alice},
        ))["result"]
        assert pending["resultType"] == "input_required"
        assert all(request["method"] == "elicitation/create" for request in pending["inputRequests"].values())
        answer = ElicitResult(
            action="accept", content={"confirmed": True},
        ).model_dump(by_alias=True, exclude_none=True)
        resumed = {
            **original,
            "id": 2,
            "params": {
                **original["params"], "requestState": pending["requestState"],
                "inputResponses": {name: answer for name in pending["inputRequests"]},
            },
        }
        rejected = response_json(httpx2.post(
            resource, json=resumed, headers={**headers, "Authorization": "Bearer " + bob},
        ), request_id=2)
        assert rejected["error"]["code"] == -32602
        assert rejected["error"]["message"] == "Invalid or expired requestState"
        resumed["id"] = 3
        accepted = response_json(httpx2.post(
            resource, json=resumed, headers={**headers, "Authorization": "Bearer " + alice},
        ), request_id=3)
        assert accepted["result"]["structuredContent"] == {"id": 1, "value": "approved entry"}
