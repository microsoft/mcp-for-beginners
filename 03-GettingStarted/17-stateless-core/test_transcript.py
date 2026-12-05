"""Replay wire-transcript.json against any language's 3.17 server over stdio.

Usage: python test_transcript.py -- <server command> [arguments]
"""

import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tests"))
from modern_wire import running, sample_command

COMMAND = sample_command(sys.argv)
TRANSCRIPT = json.loads((Path(__file__).with_name("wire-transcript.json")).read_text(encoding="utf-8"))


def substitute(value, captures):
    if isinstance(value, str) and value.startswith("<capture:"):
        return captures[value[len("<capture:"):-1]]
    if isinstance(value, dict):
        return {key: substitute(item, captures) for key, item in value.items()}
    if isinstance(value, list):
        return [substitute(item, captures) for item in value]
    return value


def normalized_content(result):
    if "structuredContent" in result:
        return result["structuredContent"]
    return json.loads(result["content"][0]["text"])


def match(test, expected, actual, path, captures):
    if isinstance(expected, str) and expected == "<string>":
        test.assertIsInstance(actual, str, path)
        test.assertTrue(actual, path)
    elif isinstance(expected, str) and expected.startswith("<capture:"):
        test.assertIsInstance(actual, str, path)
        test.assertTrue(actual, path)
        captures[expected[len("<capture:"):-1]] = actual
    elif isinstance(expected, dict) and "$names" in expected:
        test.assertEqual(sorted(item["name"] for item in actual), sorted(expected["$names"]), path)
    elif isinstance(expected, dict) and "$contains" in expected:
        test.assertIn(expected["$contains"], actual, path)
    elif isinstance(expected, dict):
        test.assertIsInstance(actual, dict, path)
        for key, item in expected.items():
            test.assertIn(key, actual, f"{path}.{key}")
            match(test, item, actual[key], f"{path}.{key}", captures)
    else:
        test.assertEqual(actual, expected, path)


def exchange(wire, frame):
    wire.process.stdin.write(json.dumps(frame) + "\n")
    wire.process.stdin.flush()
    while True:
        line = wire.lines.get(timeout=15)
        if line is None:
            raise RuntimeError("Server closed stdout without answering")
        reply = json.loads(line)
        if "method" in reply and "id" in reply:
            raise AssertionError("A modern server must not send a server-to-client request here")
        if reply.get("id") == frame["id"]:
            return reply


class TranscriptTests(unittest.TestCase):
    def test_shared_transcript(self):
        captures: dict[str, str] = {}
        ids = [step["request"]["id"] for step in TRANSCRIPT["steps"]]
        self.assertEqual(len(ids), len(set(ids)), "Every request in the transcript needs a new ID")
        with running(COMMAND) as wire:
            for step in TRANSCRIPT["steps"]:
                with self.subTest(step=step["name"]):
                    reply = exchange(wire, substitute(copy.deepcopy(step["request"]), captures))
                    expect = step["expect"]
                    if "error" in expect:
                        self.assertIn("error", reply, step["name"])
                        match(self, expect["error"], reply["error"], "error", captures)
                        continue
                    self.assertIn("result", reply, f"{step['name']}: {reply}")
                    if "result" in expect:
                        match(self, expect["result"], reply["result"], "result", captures)
                    if "content" in expect:
                        self.assertFalse(reply["result"].get("isError"), reply["result"])
                        match(self, expect["content"], normalized_content(reply["result"]), "content", captures)


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]], verbosity=2)
