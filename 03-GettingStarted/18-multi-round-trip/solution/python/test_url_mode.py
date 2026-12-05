"""Prove URL-mode elicitation keeps the secret on the server's own page.

Test names carry the acceptance criterion they prove:
(a) local opt-in, (b) exact destination and consent, (c) no prefetch,
(d) opaque correlation, (e) no secret through the client, (f) retry for the outcome.
Run from this folder: python -W error -m unittest -v test_url_mode
"""

import asyncio
import base64
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import queue
import re
import subprocess
import sys
import threading
import unittest
from unittest import mock
from urllib.error import HTTPError
from urllib.parse import urlencode, urlsplit
from urllib.request import ProxyHandler, Request, build_opener

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tests"))
sys.path.insert(0, str(HERE.parents[1]))
from modern_wire import capture_http, check_client_envelopes, response_message, running  # noqa: E402
from readiness import serving  # noqa: E402

from mcp import Client, MCPError  # noqa: E402
import url_client  # noqa: E402
import url_server  # noqa: E402
from url_client import UrlModeUser, call_with_browser_step, inspect_url  # noqa: E402

SECRET = "demo-key-7f3K9q2LmX"
SERVER = [sys.executable, "-W", "error", str(HERE / "url_server.py")]
FORM_SERVER = [sys.executable, "-W", "error", str(HERE / "server.py")]
ARGS = {"city": "Seattle"}
PARAMS = {"name": "demo_forecast", "arguments": ARGS}
URL_MODE = {"elicitation": {"url": {}}}
LINK = re.compile(r"/connect/([A-Za-z0-9_-]{32})")
SECRET_LIKE = re.compile(r"pass|secret|key|token|credential|card", re.IGNORECASE)
DECLINED = "decline: the demo service isn't connected, so no forecast was fetched"


class Browser:
    """The person's own browser. The MCP client never runs this code."""

    opener = build_opener(ProxyHandler({}))

    @classmethod
    def send(cls, url, data=None, headers=None):
        try:
            with cls.opener.open(Request(url, data=data, headers=headers or {}), timeout=10) as response:
                return response.status, response.read().decode(), dict(response.headers)
        except HTTPError as error:
            with error:
                return error.code, error.read().decode(), dict(error.headers)

    @classmethod
    def submit(cls, url, sign_in, key=SECRET, origin=None):
        origin = origin or "{0.scheme}://{0.netloc}".format(urlsplit(url))
        form = urlencode({"sign_in": sign_in, "api_key": key}).encode()
        return cls.send(url, form, {"Origin": origin, "Content-Type": "application/x-www-form-urlencoded"})

    @classmethod
    def complete(cls, url, sign_in):
        status, page, _ = cls.send(url)
        if status != 200:
            raise AssertionError(page)
        return cls.submit(url, sign_in)


class Person:
    """Scripted stand-in for the person at the terminal."""

    def __init__(self, choice="open", *, finish_on=1, then="retry"):
        self.choice, self.finish_on, self.then = choice, finish_on, then
        self.events, self.prompts, self.opened, self.page = [], [], [], None
        self.requests_seen_at = {}

    def consent(self, server, message, url, host, warnings):
        self.events.append("consent")
        self.prompts.append((server, message, url, host, warnings))
        self.requests_seen_at["consent"] = url_server.STORE.page_requests
        return self.choice

    def browser(self, url):
        # A real client hands the URL to the system browser; it never fetches it.
        self.events.append("browser")
        self.opened.append(url)
        self.requests_seen_at["browser"] = url_server.STORE.page_requests
        return True

    def ready(self):
        self.events.append("ready")
        if self.events.count("ready") == self.finish_on:
            self.page = Browser.complete(self.opened[-1], "local-process")
        return self.then


def in_process(person, *, opt_in=True):
    async def go():
        user = UrlModeUser('Server "Demo forecast"', consent=person.consent, browser=person.browser,
                           ready=person.ready)
        options = {"elicitation_callback": user} if opt_in else {}
        async with Client(url_server.server, mode="2026-07-28", **options) as client:
            try:
                return await call_with_browser_step(client.session, user, "demo_forecast", ARGS)
            except MCPError as error:
                # Return it from inside the client so its task group doesn't wrap it.
                return error

    printed = io.StringIO()
    with redirect_stdout(printed):
        outcome = asyncio.run(go())
    return outcome, printed.getvalue()


def connect_request(reply):
    result = reply["result"]
    if result["resultType"] != "input_required":
        raise AssertionError(reply)
    return result["inputRequests"]["connect"], result["requestState"]


def tearDownModule():
    url_server.stop_page()


class InProcessTests(unittest.TestCase):
    def setUp(self):
        url_server.STORE = url_server.ConnectStore()

    def test_a_client_without_url_opt_in_is_refused_before_any_link_exists(self):
        refused, printed = in_process(Person(), opt_in=False)
        self.assertIsInstance(refused, MCPError)
        self.assertEqual(refused.code, -32021)
        self.assertEqual(refused.data["requiredCapabilities"], URL_MODE)
        self.assertNotIn("Full URL", printed)
        self.assertEqual(url_server.STORE.pending, {})
        self.assertEqual(url_server.STORE.page_requests, 0)

    def test_b_consent_sees_exact_url_and_host_before_browser_opens(self):
        person = Person()
        outcome, _ = in_process(person)
        self.assertTrue(outcome.startswith("complete: Demo forecast for Seattle"), outcome)
        self.assertEqual(person.events, ["consent", "browser", "ready"])
        server, _, url, host, warnings = person.prompts[0]
        self.assertEqual(server, 'Server "Demo forecast"')
        self.assertEqual(person.opened, [url])
        self.assertEqual(host, urlsplit(url).netloc)
        self.assertIn("Loopback HTTP is for local development only.", warnings)

    def test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser(self):
        for choice, action in (("decline", "decline"), ("cancel", "cancel"), ("yes", "cancel")):
            with self.subTest(choice=choice):
                url_server.STORE = url_server.ConnectStore()
                person = Person(choice)
                with mock.patch("builtins.input", return_value=choice):
                    person.consent = lambda *shown, p=person: (p.events.append("consent"),
                                                               url_client.ask_consent(*shown))[1]
                    outcome, printed = in_process(person)
                self.assertEqual(outcome, f"error: {action}: the demo service isn't connected, "
                                          "so no forecast was fetched")
                if action == "decline":
                    self.assertEqual(outcome, "error: " + DECLINED)
                self.assertEqual(person.events, ["consent"])
                self.assertIn("Full URL: http://127.0.0.1:", printed)
                self.assertEqual(url_server.STORE.page_requests, 0)
                self.assertEqual(url_server.STORE.pending, {})

    def test_b_inspect_url_highlights_the_real_destination(self):
        self.assertEqual(inspect_url("https://example.com/a")[1], [])
        host, warnings = inspect_url("https://trusted.example@evil.example/connect")
        self.assertEqual(host, "evil.example")
        self.assertTrue(any("'@'" in warning for warning in warnings))
        for url in ("https://xn--exmple-cua.com/", "https://ex\u0430mple.com/"):
            self.assertTrue(any("Punycode" in warning for warning in inspect_url(url)[1]), url)
        self.assertIn("This page isn't HTTPS. Don't enter secrets.", inspect_url("http://example.com/")[1])
        for url in ("javascript:alert(1)", "file:///etc/passwd", "https:///no-host"):
            with self.assertRaises(ValueError):
                inspect_url(url)
        self.assertEqual(url_client.plain("ex\u0430mple\x1b[2J", ascii_only=True), "ex\\u0430mple\\u001b[2J")

    def test_c_no_request_reaches_the_page_until_the_person_loads_it(self):
        person = Person()
        in_process(person)
        self.assertEqual(person.requests_seen_at, {"consent": 0, "browser": 0})
        # Exactly the person's own GET and POST; nothing fetched it for preview or metadata.
        self.assertEqual(url_server.STORE.page_requests, 2)

    def test_c_cancel_after_opening_leaves_the_page_untouched(self):
        person = Person(finish_on=0, then="cancel")
        outcome, _ = in_process(person)
        self.assertTrue(outcome.startswith("error: cancel:"), outcome)
        self.assertEqual(url_server.STORE.page_requests, 0)

    def test_e_secret_stays_out_of_client_output_and_callbacks(self):
        person = Person()
        outcome, printed = in_process(person)
        self.assertEqual(person.page[0], 200)
        self.assertEqual(url_server.STORE.keys, {"local-process": SECRET})
        for seen in (outcome, printed, repr(person.prompts), repr(person.opened), person.page[1]):
            self.assertNotIn(SECRET, seen)

    def test_f_accept_before_finishing_reprompts_same_url_without_new_consent(self):
        person = Person(finish_on=2)
        outcome, printed = in_process(person)
        self.assertTrue(outcome.startswith("complete: Demo forecast for Seattle"), outcome)
        self.assertEqual(person.events, ["consent", "browser", "ready", "ready"])
        self.assertEqual(printed.count("input_required: original request has ended"), 2)
        self.assertIn("browser step isn't finished", printed)

    def test_f_later_calls_use_the_stored_key_without_prompting(self):
        in_process(Person())
        again = Person()
        outcome, printed = in_process(again)
        self.assertTrue(outcome.startswith("complete: Demo forecast for Seattle"), outcome)
        self.assertEqual(again.events, [])
        self.assertNotIn("input_required", printed)


class PageTests(unittest.TestCase):
    def setUp(self):
        url_server.STORE = url_server.ConnectStore()
        self.url = f"{url_server.page_origin()}/connect/{url_server.STORE.start('alice')}"

    def test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links(self):
        self.assertEqual(Browser.submit(self.url, "local-bob")[0], 403)
        self.assertEqual(Browser.submit(self.url, "local-alice", origin="https://evil.example")[0], 403)
        self.assertEqual(Browser.send(self.url, headers={"Host": "localhost"})[0], 403)
        self.assertEqual(Browser.submit(self.url, "local-alice", key="short")[0], 400)
        self.assertEqual(Browser.send(url_server.page_origin() + "/connect/" + "A" * 32)[0], 404)
        self.assertEqual(url_server.STORE.keys, {})

    def test_page_never_echoes_the_key_and_each_link_works_once(self):
        status, page, headers = Browser.send(self.url)
        self.assertEqual(status, 200)
        self.assertIn('type="password"', page)
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertIn("form-action 'self'", headers["Content-Security-Policy"])
        status, body, _ = Browser.submit(self.url, "local-alice")
        self.assertEqual(status, 200)
        self.assertNotIn(SECRET, body)
        self.assertEqual(url_server.STORE.keys, {"alice": SECRET})
        self.assertEqual(Browser.send(self.url)[0], 404)


class StdioWireTests(unittest.TestCase):
    def test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields(self):
        # Elicitation spec: servers MUST NOT use form mode for passwords, API keys, or tokens.
        with running(FORM_SERVER) as wire:
            form = wire.call("tools/call", {"name": "preview_note", "arguments": {"topic": "MCP"}},
                             capabilities={"elicitation": {"form": {}}})
        params = form["result"]["inputRequests"]["style"]["params"]
        self.assertEqual(params["mode"], "form")
        for name, field in params["requestedSchema"]["properties"].items():
            self.assertNotRegex(name, SECRET_LIKE)
            self.assertNotIn(field.get("format"), {"password"})
            self.assertTrue(field.get("enum"), f"{name} should be a choice, not free text")
        with running(SERVER) as wire:
            request, _ = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
            # The secret field exists only on the server's own page.
            status, page, _ = Browser.send(request["params"]["url"])
        self.assertEqual(request["params"]["mode"], "url")
        self.assertNotIn("requestedSchema", request["params"])
        self.assertEqual(status, 200)
        self.assertIn('type="password"', page)

    def test_a_server_sends_url_mode_only_after_opt_in(self):
        with running(SERVER) as wire:
            for capabilities in (None, {"elicitation": {}}, {"elicitation": {"form": {}}}):
                with self.subTest(capabilities=capabilities):
                    reply = wire.call("tools/call", PARAMS, capabilities=capabilities)
                    self.assertNotIn("result", reply)
                    self.assertEqual(reply["error"]["code"], -32021)
                    self.assertEqual(reply["error"]["data"]["requiredCapabilities"], URL_MODE)
            request, _ = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
            self.assertEqual(request["method"], "elicitation/create")
            self.assertEqual(set(request["params"]), {"mode", "message", "url"})
            self.assertEqual(request["params"]["mode"], "url")

    def test_d_link_and_state_are_random_and_carry_no_user_data(self):
        with running(SERVER) as wire:
            first, state = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
            second, _ = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
        url = urlsplit(first["params"]["url"])
        self.assertEqual((url.scheme, url.hostname, url.query, url.fragment, url.username), ("http", "127.0.0.1", "", "", None))
        link = LINK.fullmatch(url.path).group(1)
        self.assertNotEqual(link, LINK.fullmatch(urlsplit(second["params"]["url"]).path).group(1))
        self.assertNotIn("elicitationId", first["params"])
        self.assertNotIn(link, state)
        self.assertTrue(state.startswith("v1."))
        sealed = base64.urlsafe_b64decode(state[3:] + "=" * (-len(state[3:]) % 4))
        self.assertNotIn(link.encode(), sealed)
        for private in ("local-process", "Seattle"):
            self.assertNotIn(private, first["params"]["url"])
            self.assertNotIn(private, state)
            self.assertNotIn(private.encode(), sealed)

    def test_f_outcome_comes_only_from_retrying_the_original_request(self):
        with running(SERVER) as wire:
            request, state = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
            url = request["params"]["url"]
            accept = {"connect": {"action": "accept"}}
            early = wire.call("tools/call", {**PARAMS, "requestState": state, "inputResponses": accept},
                              capabilities=URL_MODE)
            self.assertEqual(connect_request(early)[0]["params"]["url"], url)
            missing = wire.call("tools/call", {**PARAMS, "requestState": state}, capabilities=URL_MODE)
            self.assertEqual(connect_request(missing)[0]["params"]["url"], url)
            tampered = wire.call("tools/call", {**PARAMS, "requestState": state[:-4] + "AAAA",
                                                "inputResponses": accept}, capabilities=URL_MODE)
            self.assertEqual(tampered["error"]["code"], -32602)
            moved = wire.call("tools/call", {"name": "demo_forecast", "arguments": {"city": "Paris"},
                                             "requestState": state, "inputResponses": accept}, capabilities=URL_MODE)
            self.assertIn("error", moved)
            self.assertEqual(Browser.complete(url, "local-process")[0], 200)
            done = wire.call("tools/call", {**PARAMS, "requestState": state, "inputResponses": accept},
                             capabilities=URL_MODE)
            self.assertEqual(done["result"]["resultType"], "complete")
            self.assertIn("Demo forecast for Seattle", done["result"]["content"][0]["text"])
            self.assertNotIn(SECRET, json.dumps(done))
            ids = [message["id"] for message in wire.sent]
            self.assertEqual(len(ids), len(set(ids)))

    def test_decline_discards_the_link_and_a_replay_starts_over(self):
        with running(SERVER) as wire:
            request, state = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
            declined = wire.call("tools/call", {**PARAMS, "requestState": state,
                                                "inputResponses": {"connect": {"action": "decline"}}},
                                 capabilities=URL_MODE)
            self.assertTrue(declined["result"]["isError"])
            self.assertEqual(declined["result"]["content"][0]["text"], DECLINED)
            self.assertEqual(Browser.send(request["params"]["url"])[0], 404)
            replay = wire.call("tools/call", {**PARAMS, "requestState": state,
                                              "inputResponses": {"connect": {"action": "accept"}}},
                               capabilities=URL_MODE)
            self.assertNotEqual(connect_request(replay)[0]["params"]["url"], request["params"]["url"])


class HttpWireTests(unittest.TestCase):
    def test_link_and_state_stay_bound_to_the_user_who_started(self):
        with serving(SERVER) as wire:
            request, state = connect_request(wire.call("tools/call", PARAMS, capabilities=URL_MODE))
            url = request["params"]["url"]
            self.assertEqual(Browser.submit(url, "local-bob")[0], 403)
            accept = {"connect": {"action": "accept"}}
            stolen = wire.call("tools/call", {**PARAMS, "requestState": state, "inputResponses": accept},
                               capabilities=URL_MODE, owner="bob")
            self.assertEqual(stolen["error"]["code"], -32602)
            self.assertEqual(Browser.complete(url, "local-alice")[0], 200)
            done = wire.call("tools/call", {**PARAMS, "requestState": state, "inputResponses": accept},
                             capabilities=URL_MODE)
            self.assertEqual(done["result"]["resultType"], "complete")
            bob = wire.call("tools/call", PARAMS, capabilities=URL_MODE, owner="bob")
            self.assertEqual(bob["result"]["resultType"], "input_required")


class CliEndToEndTests(unittest.TestCase):
    """Run url_client.py against the HTTP server through a transparent recorder."""

    @classmethod
    def setUpClass(cls):
        with serving(SERVER) as wire, capture_http(wire.url) as (proxy, messages):
            process = subprocess.Popen(
                [sys.executable, "-u", "-W", "error", "url_client.py", "--url", proxy, "--no-browser"],
                cwd=HERE, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, encoding="utf-8",
            )
            lines = queue.Queue()
            errors = []
            threading.Thread(target=lambda: [lines.put(line) for line in process.stdout] + [lines.put(None)],
                             daemon=True).start()
            threading.Thread(target=lambda: errors.extend(process.stderr), daemon=True).start()
            watchdog = threading.Timer(60, process.kill)
            watchdog.start()
            try:
                process.stdin.write("open\n")
                process.stdin.flush()
                transcript = []
                while not transcript or not transcript[-1].startswith("Full URL: "):
                    line = lines.get(timeout=30)
                    if line is None:
                        raise AssertionError("Client exited early:\n" + "".join(transcript + errors))
                    transcript.append(line)
                cls.frames_before_page = len(messages)
                cls.page = Browser.complete(transcript[-1].removeprefix("Full URL: ").strip(), "local-alice")
                process.stdin.write("\n")
                process.stdin.close()
                process.wait(timeout=30)
                while (line := lines.get(timeout=10)) is not None:
                    transcript.append(line)
            finally:
                watchdog.cancel()
                if process.poll() is None:
                    process.kill()
                    process.wait()
                process.stdout.close()
                process.stderr.close()
            cls.returncode = process.returncode
            cls.stdout, cls.stderr, cls.messages = "".join(transcript), "".join(errors), list(messages)

    def calls(self):
        return [(request, response_message(body)) for request, _, body in self.messages
                if request["method"] == "tools/call"]

    def test_a_client_opts_in_to_url_mode_on_every_request(self):
        self.assertEqual(self.returncode, 0, self.stderr)
        check_client_envelopes(self, self.messages)
        for request, _ in self.calls():
            capabilities = request["params"]["_meta"]["io.modelcontextprotocol/clientCapabilities"]
            self.assertIn("url", capabilities["elicitation"])

    def test_b_cli_shows_the_exact_server_url_and_destination_before_opening(self):
        sent = self.calls()[0][1]["result"]["inputRequests"]["connect"]["params"]["url"]
        lines = self.stdout.splitlines()
        self.assertIn(f"Full URL: {sent}", lines)
        self.assertIn(f"Destination: >>> {urlsplit(sent).netloc} <<<", lines)
        self.assertLess(self.stdout.index("open / decline / cancel:"),
                        self.stdout.index("Copy the full URL above into your browser."))

    def test_c_cli_sent_nothing_new_while_the_person_used_the_page(self):
        self.assertEqual(self.page[0], 200)
        methods = [request["method"] for request, _, _ in self.messages]
        # Before the page step: discovery and the first call only. The next frame is the retry.
        self.assertEqual(methods[:self.frames_before_page], ["server/discover", "tools/call"])
        self.assertEqual(methods[self.frames_before_page], "tools/call")
        self.assertIn("requestState", self.messages[self.frames_before_page][0]["params"])

    def test_e_secret_absent_from_every_client_visible_frame(self):
        self.assertEqual(self.page[0], 200)
        self.assertGreaterEqual(len(self.messages), 3)
        for request, headers, body in self.messages:
            self.assertNotIn(SECRET, json.dumps(request))
            self.assertNotIn(SECRET, json.dumps(headers))
            self.assertNotIn(SECRET, body)
        self.assertNotIn(SECRET, self.stdout)
        self.assertNotIn(SECRET, self.stderr)

    def test_f_cli_retries_original_request_and_never_sends_elicitation_complete(self):
        methods = [request["method"] for request, _, _ in self.messages]
        # The SDK lists tools after a successful call to validate any output schema.
        self.assertEqual(methods, ["server/discover", "tools/call", "tools/call", "tools/list"])
        self.assertFalse([body for _, _, body in self.messages if "elicitation/complete" in body])
        (first, pending), (retry, final) = self.calls()
        self.assertNotEqual(first["id"], retry["id"])
        self.assertEqual((retry["params"]["name"], retry["params"]["arguments"]),
                         (first["params"]["name"], first["params"]["arguments"]))
        self.assertEqual(retry["params"]["requestState"], pending["result"]["requestState"])
        self.assertEqual(retry["params"]["inputResponses"], {"connect": {"action": "accept"}})
        self.assertEqual(final["result"]["resultType"], "complete")
        self.assertIn("complete: Demo forecast for Seattle", self.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
