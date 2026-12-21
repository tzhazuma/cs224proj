#!/usr/bin/env python3
"""Offline tests for the SecVulEval agent runner (no paid API calls)."""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import threading
import unittest
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import secvul_agent  # noqa: E402
from secvul_runner.datasets import FunctionSample, load_dataset  # noqa: E402
from secvul_runner.validation import OutputSchemaError, analyze_repair  # noqa: E402


VULN_BODY = (
    "int copy(char *dst, const char *src, int n) {\n"
    "  for (int i = 0; i < n; i++) dst[i] = src[i];\n"
    "  return 0;\n"
    "}"
)
FIXED_BODY = (
    "int copy(char *dst, const char *src, int n) {\n"
    "  /* REFERENCE_ONLY_MARKER_777 */\n"
    "  if (n > 64) return -1;\n"
    "  for (int i = 0; i < n; i++) dst[i] = src[i];\n"
    "  return 0;\n"
    "}"
)
DETECTION_VULN = json.dumps(
    {
        "is_vulnerable": True,
        "confidence": 0.82,
        "evidence_lines": [2],
        "mechanism": "unbounded copy length",
        "counterfactual_fix": "add a length check before the loop",
    }
)
CRITIQUE_RETRACT = json.dumps(
    {
        "decision": "retract",
        "confidence": 0.91,
        "concrete_guard": "line 1 signature restricts n by caller invariant",
        "reason": "claimed defect is disproved by the in-function guard",
    }
)
REPAIR_NOOP = json.dumps(
    {
        "edits": [
            {
                "old": "  for (int i = 0; i < n; i++) dst[i] = src[i];",
                "new": "  for (int i = 0; i < n; i++) dst[i] = src[i];",
            }
        ]
    }
)
REPAIR_VALID = json.dumps(
    {
        "edits": [
            {
                "old": "  for (int i = 0; i < n; i++) dst[i] = src[i];",
                "new": "  if (n > 64) return -1;\n  for (int i = 0; i < n; i++) dst[i] = src[i];",
            }
        ]
    }
)
REPAIR_MISSING = json.dumps({"edits": [{"old": "not present in source", "new": "x"}]})
SEMANTIC_OK = json.dumps(
    {
        "behavior_preserved": True,
        "verdict": "accept",
        "risk": "",
        "reason": "same loop with an early length guard",
    }
)


def _sample_context() -> str:
    return (
        "{'Execution Environment': array(['linux'], dtype=object), "
        "'Globals': array(['g_buffer'], dtype=object), "
        "'Explanation': array(['buffer overflow CVE-2020-1234 CWE-787'], dtype=object), "
        "'CVE': array(['CVE-2020-1234'], dtype=object)}"
    )


def _make_independent(path: Path, count: int = 2) -> None:
    samples = []
    for pos in range(count):
        samples.append(
            {
                "idx": 100 + pos,
                "is_vulnerable": True,
                "func_body": VULN_BODY,
                "func_name": f"secret_func_name_{pos}",
                "project": f"secret_project_{pos}",
                "filepath": f"secret_dir/file_{pos}.cpp",
                "context": _sample_context() if pos == 0 else None,
                "commit_message": f"SECRET_COMMIT_MESSAGE_{pos}",
                "fixed_func_idx": 900 + pos,
                "cve_list": ["CVE-2020-1234"],
                "cwe_list": ["CWE-787"],
                "changed_lines": [[2, "SECRET_CHANGED_LINE"]],
            }
        )
    payload = {
        "metadata": {
            "sample_count": len(samples),
            "vulnerable_count": len(samples),
            "non_vulnerable_count": 0,
        },
        "samples": samples,
    }
    path.write_text(json.dumps(payload), encoding="utf-8")


def _make_pairs(path: Path) -> None:
    vuln = {
        "idx": 101,
        "is_vulnerable": True,
        "func_body": VULN_BODY,
        "func_name": "secret_pair_func",
        "project": "secret_pair_project",
        "filepath": "secret_pair_dir/file.cpp",
        "context": _sample_context(),
        "commit_message": "SECRET_COMMIT_MESSAGE_PAIR",
        "fixed_func_idx": 102,
        "cve_list": ["CVE-2021-9999"],
        "cwe_list": ["CWE-787"],
        "changed_lines": [[2, "SECRET_CHANGED_LINE"]],
    }
    fixed = {
        "idx": 102,
        "is_vulnerable": False,
        "func_body": FIXED_BODY,
        "func_name": "secret_pair_func",
        "project": "secret_pair_project",
        "filepath": "secret_pair_dir/file.cpp",
        "context": None,
        "fixed_func_idx": 102,
        "cve_list": ["CVE-2021-9999"],
        "cwe_list": ["CWE-787"],
    }
    payload = {
        "metadata": {"pair_count": 1, "function_count": 2},
        "pairs": [{"pair_id": "101:102", "vulnerable": vuln, "fixed": fixed}],
    }
    path.write_text(json.dumps(payload), encoding="utf-8")


def _envelope(content: str, prompt: int = 10, completion: int = 5) -> str:
    return json.dumps(
        {
            "id": "fake-id",
            "model": "fake-model",
            "choices": [
                {"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}
            ],
            "usage": {
                "prompt_tokens": prompt,
                "completion_tokens": completion,
                "total_tokens": prompt + completion,
            },
        }
    )


class _Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        raw = self.rfile.read(length)
        try:
            body = json.loads(raw.decode("utf-8"))
        except Exception:
            body = raw.decode("utf-8", errors="replace")
        server = self.server
        with server.lock:
            server.requests.append(
                {
                    "path": self.path,
                    "headers": {k.lower(): v for k, v in self.headers.items()},
                    "body": body,
                }
            )
            if server.responses:
                status, payload = server.responses.pop(0)
                if callable(payload):
                    status, payload = payload(body)
            else:
                status, payload = 500, '{"error":"no scripted response"}'
        data = payload.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):  # silence test server
        return


class ScriptedServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, responses):
        super().__init__(("127.0.0.1", 0), _Handler)
        self.responses = list(responses)
        self.requests = []
        self.lock = threading.Lock()


@contextmanager
def fake_server(responses):
    server = ScriptedServer(responses)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        host, port = server.server_address
        yield f"http://{host}:{port}/v1", server
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


def _all_file_text(root: Path) -> str:
    chunks = []
    for path in sorted(root.rglob("*")):
        if path.is_file():
            chunks.append(path.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(chunks)


class PromptAndSchemaTests(unittest.TestCase):
    def _sample(self) -> FunctionSample:
        return FunctionSample(
            sample_id="idx:1",
            unit_id="1",
            idx=1,
            label=True,
            func_body=VULN_BODY,
            func_name="secret_func_name_zzz",
            project="secret_project_zzz",
            filepath="secret_dir/secret_file.cpp",
            context_raw=_sample_context(),
            fixed_func_idx=902,
            pair_id=None,
            side=None,
        )

    def test_prompt_construction_schema_and_leakage(self):
        sample = self._sample()
        detection = secvul_agent.build_detection_messages(sample)
        self.assertEqual(detection[0]["role"], "system")
        for key in (
            "is_vulnerable",
            "confidence",
            "evidence_lines",
            "mechanism",
            "counterfactual_fix",
        ):
            self.assertIn(key, detection[0]["content"])
        repair = secvul_agent.build_repair_messages(sample)
        self.assertEqual(repair[0]["role"], "system")
        self.assertIn('"edits"', repair[0]["content"])
        self.assertIn('"old"', repair[0]["content"])
        self.assertIn('"new"', repair[0]["content"])
        all_text = "\n".join(m["content"] for m in detection + repair)
        self.assertIn(VULN_BODY, all_text)
        self.assertIn("linux", all_text)
        self.assertIn("g_buffer", all_text)
        for forbidden in (
            "CVE",
            "CWE",
            "Explanation",
            "secret_func_name_zzz",
            "secret_project_zzz",
            "secret_dir",
            "SECRET_COMMIT_MESSAGE",
            "SECRET_CHANGED_LINE",
            "fixed_func_idx",
            FIXED_BODY,
            "REFERENCE_ONLY_MARKER_777",
        ):
            self.assertNotIn(forbidden, all_text)
        safe_ctx, meta = secvul_agent.safe_context_for(sample)
        self.assertTrue(meta["used"])
        self.assertIsNotNone(safe_ctx)
        self.assertNotIn("CVE", safe_ctx)
        self.assertNotIn("Explanation", safe_ctx)

        critique = secvul_agent.build_critique_messages(sample, DETECTION_VULN, json.loads(DETECTION_VULN))
        self.assertEqual(critique[-2], {"role": "assistant", "content": DETECTION_VULN})
        self.assertEqual(critique[-1]["role"], "user")
        self.assertIn("retract", critique[0]["content"].lower())

        review = secvul_agent.build_semantic_review_messages(VULN_BODY, VULN_BODY)
        review_text = chr(10).join(message["content"] for message in review)
        self.assertIn(VULN_BODY, review_text)
        self.assertNotIn("REFERENCE_ONLY_MARKER_777", review_text)
        self.assertIn("no reference", review[0]["content"].lower())

    def test_detection_critique_repair_and_review_validators(self):
        parsed, checks = secvul_agent.validate_detection_response(DETECTION_VULN, line_count=4)
        self.assertTrue(parsed["is_vulnerable"])
        self.assertEqual(parsed["evidence_lines"], [2])
        self.assertTrue(checks["valid"])
        bad_cases = [
            "```json\n" + DETECTION_VULN + "\n```",
            json.dumps({"is_vulnerable": True, "confidence": 0.5}),
            json.dumps(
                {
                    "is_vulnerable": True,
                    "confidence": 1.5,
                    "evidence_lines": [1],
                    "mechanism": "x",
                    "counterfactual_fix": "y",
                }
            ),
            json.dumps(
                {
                    "is_vulnerable": True,
                    "confidence": 0.5,
                    "evidence_lines": [9],
                    "mechanism": "x",
                    "counterfactual_fix": "y",
                }
            ),
        ]
        for content in bad_cases:
            with self.assertRaises(OutputSchemaError):
                secvul_agent.validate_detection_response(content, line_count=4)

        critique, cmeta = secvul_agent.validate_critique_response(CRITIQUE_RETRACT)
        self.assertEqual(critique["decision"], "retract")
        self.assertTrue(cmeta["retracted"])
        no_guard = json.dumps(
            {"decision": "retract", "confidence": 0.9, "concrete_guard": "", "reason": "x"}
        )
        with self.assertRaises(OutputSchemaError):
            secvul_agent.validate_critique_response(no_guard)
        keep = json.dumps(
            {"decision": "keep", "confidence": 0.8, "concrete_guard": "", "reason": "still defect"}
        )
        parsed_keep, keep_meta = secvul_agent.validate_critique_response(keep)
        self.assertEqual(parsed_keep["decision"], "keep")
        self.assertFalse(keep_meta["retracted"])

        edits, meta = secvul_agent.validate_repair_edits(REPAIR_VALID)
        self.assertEqual(meta["edit_count"], 1)
        self.assertEqual(set(edits), {"edits"})
        for bad in (
            json.dumps({"edits": []}),
            json.dumps({"edits": [{"old": "", "new": "x"}]}),
            json.dumps({"edits": [{"old": "a", "new": "b", "extra": 1}]}),
            json.dumps({"fixed_function": "int f(){}"}),
        ):
            with self.assertRaises(OutputSchemaError):
                secvul_agent.validate_repair_edits(bad)

        review, review_meta = secvul_agent.validate_semantic_review_response(SEMANTIC_OK)
        self.assertEqual(review["verdict"], "accept")
        self.assertTrue(review_meta["advisory_only"])

    def test_apply_edits_and_structural_validation(self):
        applied = secvul_agent.apply_edits(VULN_BODY, json.loads(REPAIR_VALID)["edits"])
        self.assertIn("if (n > 64) return -1;", applied)
        self.assertNotIn("REFERENCE_ONLY_MARKER_777", applied)
        checks = analyze_repair(applied, VULN_BODY)
        self.assertTrue(checks["complete_function"])
        self.assertTrue(checks["changed_from_input"])

        sequential = secvul_agent.apply_edits(
            "one two three",
            [{"old": "two", "new": "TWO"}, {"old": "TWO three", "new": "final"}],
        )
        self.assertEqual(sequential, "one final")

        with self.assertRaises(secvul_agent.EditApplyError) as ctx:
            secvul_agent.apply_edits(VULN_BODY, json.loads(REPAIR_MISSING)["edits"])
        self.assertIn("not found", str(ctx.exception))
        with self.assertRaises(secvul_agent.EditApplyError) as ctx:
            secvul_agent.apply_edits("aa", [{"old": "a", "new": "b"}])
        self.assertIn("ambiguous", str(ctx.exception))
        with self.assertRaises(secvul_agent.EditApplyError):
            secvul_agent.apply_edits(VULN_BODY, [])

        unchanged = secvul_agent.apply_edits(VULN_BODY, json.loads(REPAIR_NOOP)["edits"])
        unchanged_checks = analyze_repair(unchanged, VULN_BODY)
        self.assertFalse(unchanged_checks["changed_from_input"])
        broken_checks = analyze_repair("int f(int x) {\n  return x;\n", VULN_BODY)
        self.assertFalse(broken_checks["complete_function"])
        self.assertFalse(broken_checks["balanced_delimiters"])

    def test_redaction_helpers_and_config_public_dict(self):
        secret = "sk-supersecret-1234567890"
        text = f"Authorization: Bearer {secret}\nkey={secret}\nX: Bearer abc.def-ghi"
        redacted = secvul_agent.redact_secrets(text, secret)
        self.assertNotIn(secret, redacted)
        self.assertNotIn("abc.def-ghi", redacted)
        nested = secvul_agent.redact_value({"a": [secret, "Bearer xyz123"], "b": 1}, secret)
        self.assertNotIn(secret, json.dumps(nested))
        self.assertEqual(nested["b"], 1)
        config = secvul_agent.AgentConfig(
            base_url="http://127.0.0.1:9/v1",
            model="fake",
            extra_headers={"X-Custom-Auth": "header-secret-value"},
        )
        public = config.public_dict()
        dumped = json.dumps(public)
        self.assertNotIn("header-secret-value", dumped)
        self.assertFalse(public["api_key_value_stored"])
        self.assertEqual(public["extra_header_names"], ["X-Custom-Auth"])

    def test_default_split_dataset_discovery(self):
        path = secvul_agent.resolve_dataset_path("independent", "test")
        self.assertEqual(path.name, "test_detection_160.json")
        dataset = load_dataset(path, "independent").limited(1)
        self.assertEqual(dataset.unit_count, 1)
        items = secvul_agent.build_work_items(dataset, "detection", 0)
        self.assertEqual(len(items), 1)
        self.assertNotIn("CVE", json.dumps(secvul_agent.build_detection_messages(items[0].sample)))


class ScriptedFlowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.ind_path = self.root / "independent.json"
        self.pair_path = self.root / "pairs.json"
        _make_independent(self.ind_path, 2)
        _make_pairs(self.pair_path)
        self.ind_dataset = load_dataset(self.ind_path, "independent")
        self.pair_dataset = load_dataset(self.pair_path, "pairs")

    def tearDown(self):
        self.tmp.cleanup()

    def _config(self, url: str, **kwargs) -> secvul_agent.AgentConfig:
        defaults = dict(
            base_url=url,
            model="fake-model",
            api_key_env="FAKE_KEY",
            backoff_base_seconds=0.0,
            backoff_cap_seconds=0.0,
            http_max_attempts=1,
            self_critique=False,
            semantic_review=False,
            max_repair_attempts=2,
            workers=1,
        )
        defaults.update(kwargs)
        return secvul_agent.AgentConfig(**defaults)

    def test_detection_critique_retract_and_no_key_leak(self):
        secret = "sk-test-secret-abcdef123456"
        responses = [(200, _envelope(DETECTION_VULN)), (200, _envelope(CRITIQUE_RETRACT))]
        with fake_server(responses) as (url, server):
            config = self._config(url, self_critique=True)
            out = self.root / "det_out"
            summary = secvul_agent.run_task(
                self.ind_dataset.limited(1),
                task="detection",
                config=config,
                out_dir=out,
                limit=1,
                api_key=secret,
            )
            self.assertEqual(summary["status"], "completed")
            self.assertEqual(summary["counts"]["by_status"]["ok"], 1)
            records = [
                json.loads(line)
                for line in (out / "results.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual(len(records), 1)
            record = records[0]
            self.assertEqual(record["status"], "ok")
            detection = record["detection"]
            self.assertEqual([t["stage"] for t in detection["turns"]], ["initial", "critique"])
            self.assertEqual(detection["final"]["is_vulnerable"], False)
            self.assertTrue(detection["final"]["retracted"])
            self.assertEqual(
                detection["final"]["concrete_guard"],
                json.loads(CRITIQUE_RETRACT)["concrete_guard"],
            )
            self.assertEqual(record["usage"]["prompt_tokens"], 20)
            self.assertEqual(record["usage"]["completion_tokens"], 10)
            self.assertEqual(record["usage"]["total_tokens"], 30)
            self.assertEqual(record["usage"]["calls"], 2)

            self.assertEqual(len(server.requests), 2)
            first_body = "\n".join(
                message["content"] for message in server.requests[0]["body"]["messages"]
            )
            self.assertIn(VULN_BODY, first_body)
            self.assertIn("linux", first_body)
            for forbidden in (
                "CVE-2020-1234",
                "CWE-787",
                "secret_project_0",
                "secret_func_name_0",
                "secret_dir/file_0.cpp",
                "SECRET_COMMIT_MESSAGE_0",
                "SECRET_CHANGED_LINE",
                "fixed_func_idx",
            ):
                self.assertNotIn(forbidden, first_body)
            self.assertEqual(
                server.requests[0]["headers"]["authorization"], f"Bearer {secret}"
            )
            second_messages = server.requests[1]["body"]["messages"]
            self.assertIn("Verify the previous judgment", second_messages[-1]["content"])
            self.assertIn(DETECTION_VULN, [m["content"] for m in second_messages])

            artifact_text = _all_file_text(out)
            self.assertNotIn(secret, artifact_text)
            self.assertNotIn("Bearer sk-", artifact_text)
            self.assertIsNone(
                re.search(r"authorization\s*[:=]\s*bearer", artifact_text, re.IGNORECASE)
            )

    def test_repair_retry_on_unchanged_then_valid_with_semantic_review(self):
        responses = [
            (200, _envelope(REPAIR_NOOP)),
            (200, _envelope(REPAIR_VALID)),
            (200, _envelope(SEMANTIC_OK)),
        ]
        with fake_server(responses) as (url, server):
            config = self._config(url, semantic_review=True, max_repair_attempts=2)
            out = self.root / "repair_out"
            summary = secvul_agent.run_task(
                self.pair_dataset,
                task="repair",
                config=config,
                out_dir=out,
                api_key="sk-repair-secret-12345678",
            )
            self.assertEqual(summary["status"], "completed")
            record = json.loads(
                (out / "results.jsonl").read_text(encoding="utf-8").splitlines()[0]
            )
            self.assertEqual(record["sample_id"], "pair:101:102:vulnerable")
            repair = record["repair"]
            self.assertEqual(repair["status"], "ok")
            self.assertEqual(len(repair["attempts"]), 2)
            first_val = repair["attempts"][0]["validation"]
            self.assertFalse(first_val["valid"])
            self.assertIn("did not change", first_val["error"])
            second_val = repair["attempts"][1]["validation"]
            self.assertTrue(second_val["valid"])
            self.assertTrue(second_val["complete_function"])
            self.assertTrue(second_val["changed_from_input"])
            fixed = repair["final_fixed_code"]
            self.assertIn("if (n > 64) return -1;", fixed)
            self.assertTrue(repair["structural_valid"])
            self.assertEqual(repair["semantic_review"]["status"], "ok")
            self.assertEqual(repair["semantic_review"]["parsed"]["verdict"], "accept")

            self.assertEqual(len(server.requests), 3)
            retry_messages = server.requests[1]["body"]["messages"]
            retry_text = "\n".join(m["content"] for m in retry_messages)
            self.assertIn("rejected", retry_text)
            self.assertIn("did not change", retry_text)
            self.assertIn(REPAIR_NOOP, [m["content"] for m in retry_messages])
            all_requests = json.dumps(server.requests, ensure_ascii=False)
            self.assertNotIn("REFERENCE_ONLY_MARKER_777", all_requests)
            self.assertNotIn("CVE-2021-9999", all_requests)
            self.assertNotIn("secret_pair_project", all_requests)
            review_text = "\n".join(m["content"] for m in server.requests[2]["body"]["messages"])
            self.assertIn(fixed, review_text)
            self.assertIn(VULN_BODY, review_text)
            self.assertNotIn("REFERENCE_ONLY_MARKER_777", review_text)

    def test_repair_apply_error_exhausts_attempts(self):
        responses = [(200, _envelope(REPAIR_MISSING)), (200, _envelope(REPAIR_MISSING))]
        with fake_server(responses) as (url, server):
            config = self._config(url, semantic_review=False, max_repair_attempts=2)
            out = self.root / "repair_invalid_out"
            summary = secvul_agent.run_task(
                self.pair_dataset,
                task="repair",
                config=config,
                out_dir=out,
                api_key="sk-repair-secret-12345678",
            )
            record = json.loads(
                (out / "results.jsonl").read_text(encoding="utf-8").splitlines()[0]
            )
            self.assertEqual(summary["counts"]["by_status"]["invalid"], 1)
            self.assertEqual(record["status"], "invalid")
            repair = record["repair"]
            self.assertEqual(len(repair["attempts"]), 2)
            self.assertIsNone(repair["final_fixed_code"])
            self.assertFalse(repair["structural_valid"])
            self.assertIn("not found", repair["attempts"][0]["validation"]["error"])
            self.assertIn("not found", repair["attempts"][1]["validation"]["error"])
            self.assertEqual(len(server.requests), 2)

    def test_agent_end_to_end_repairs_pair_vulnerable_side_only(self):
        responses = [
            (200, _envelope(DETECTION_VULN)),  # vulnerable side detection
            (200, _envelope(REPAIR_VALID)),  # vulnerable side repair
            (
                200,
                _envelope(
                    json.dumps(
                        {
                            "is_vulnerable": False,
                            "confidence": 0.9,
                            "evidence_lines": [],
                            "mechanism": "guard present",
                            "counterfactual_fix": "",
                        }
                    )
                ),
            ),  # fixed side detection
        ]
        with fake_server(responses) as (url, server):
            config = self._config(url, self_critique=False, semantic_review=False)
            out = self.root / "agent_out"
            summary = secvul_agent.run_task(
                self.pair_dataset,
                task="agent",
                config=config,
                out_dir=out,
                api_key="sk-agent-secret-123456789",
            )
            self.assertEqual(summary["status"], "completed")
            records = [
                json.loads(line)
                for line in (out / "results.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual(len(records), 2)
            by_side = {record["side"]: record for record in records}
            self.assertIsNotNone(by_side["vulnerable"]["repair"])
            self.assertIsNone(by_side["fixed"]["repair"])
            self.assertEqual(by_side["vulnerable"]["status"], "ok")
            self.assertEqual(by_side["fixed"]["status"], "ok")
            self.assertIn("if (n > 64) return -1;", by_side["vulnerable"]["repair"]["final_fixed_code"])
            self.assertEqual(len(server.requests), 3)
            repair_text = "\n".join(
                m["content"] for m in server.requests[1]["body"]["messages"]
            )
            self.assertNotIn("REFERENCE_ONLY_MARKER_777", repair_text)
            detection_vuln_text = "\n".join(
                m["content"] for m in server.requests[0]["body"]["messages"]
            )
            self.assertNotIn("REFERENCE_ONLY_MARKER_777", detection_vuln_text)

    def test_agent_independent_only_repairs_when_judged_vulnerable(self):
        responses = [
            (200, _envelope(DETECTION_VULN)),  # sample 0 vulnerable -> repair
            (200, _envelope(REPAIR_VALID)),
            (
                200,
                _envelope(
                    json.dumps(
                        {
                            "is_vulnerable": False,
                            "confidence": 0.88,
                            "evidence_lines": [],
                            "mechanism": "no defect",
                            "counterfactual_fix": "",
                        }
                    )
                ),
            ),  # sample 1 not vulnerable -> no repair
        ]
        with fake_server(responses) as (url, server):
            config = self._config(url, self_critique=False, semantic_review=False)
            out = self.root / "agent_ind_out"
            secvul_agent.run_task(
                self.ind_dataset,
                task="agent",
                config=config,
                out_dir=out,
                api_key="sk-agent-secret-123456789",
            )
            records = [
                json.loads(line)
                for line in (out / "results.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertIsNotNone(records[0]["repair"])
            self.assertEqual(records[0]["repair"]["status"], "ok")
            self.assertIsNone(records[1]["repair"])
            self.assertEqual(records[1]["detection"]["status"], "ok")
            self.assertEqual(len(server.requests), 3)

    def test_resume_skips_completed_records(self):
        no_vuln = json.dumps(
            {
                "is_vulnerable": False,
                "confidence": 0.7,
                "evidence_lines": [],
                "mechanism": "no defect",
                "counterfactual_fix": "",
            }
        )
        responses = [(200, _envelope(no_vuln)), (200, _envelope(no_vuln))]
        with fake_server(responses) as (url, server):
            config = self._config(url, self_critique=False, semantic_review=False)
            out = self.root / "resume_out"
            first = secvul_agent.run_task(
                self.ind_dataset,
                task="detection",
                config=config,
                out_dir=out,
                limit=1,
                api_key="sk-resume-secret-12345678",
            )
            self.assertEqual(first["counts"]["records"], 1)
            self.assertEqual(len(server.requests), 1)
            first_record_path = next((out / "records").glob("*.json"))
            first_payload = json.loads(first_record_path.read_text(encoding="utf-8"))
            first_created = first_payload["created_at"]

            second = secvul_agent.run_task(
                self.ind_dataset,
                task="detection",
                config=config,
                out_dir=out,
                limit=2,
                resume=True,
                api_key="sk-resume-secret-12345678",
            )
            self.assertEqual(second["counts"]["records"], 2)
            self.assertEqual(second["counts"]["skipped_resume"], 1)
            self.assertEqual(second["counts"]["executed"], 1)
            self.assertEqual(len(server.requests), 2)
            records = [
                json.loads(line)
                for line in (out / "results.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual(records[0]["created_at"], first_created)
            self.assertEqual(len(records), 2)

            with self.assertRaises(secvul_agent.AgentError):
                secvul_agent.run_task(
                    self.ind_dataset,
                    task="detection",
                    config=config,
                    out_dir=out,
                    limit=2,
                    resume=False,
                    api_key="sk-resume-secret-12345678",
                )

    def test_client_redacts_http_error_body_and_auth_header(self):
        secret = "sk-client-secret-9876543210"
        body = json.dumps({"error": f"invalid key {secret} Bearer {secret} token"})
        with fake_server([(401, body)]) as (url, server):
            config = self._config(url, http_max_attempts=2)
            client = secvul_agent.AgentClient(config, secret)
            result = client.complete([{"role": "user", "content": "hello"}])
            self.assertEqual(result["status"], "error")
            self.assertEqual(result["http_status"], 401)
            self.assertEqual(len(result["attempts"]), 1)
            self.assertNotIn(secret, result["raw_body"])
            self.assertNotIn("Bearer " + secret, result["raw_body"])
            self.assertEqual(server.requests[0]["headers"]["authorization"], f"Bearer {secret}")

    def test_dry_run_makes_no_network_call_and_redacts_artifacts(self):
        secret = "sk-dryrun-secret-999999999"
        header_secret = "custom-header-secret-value-123"
        out = self.root / "dry_out"
        env = {
            "FAKE_KEY": secret,
            "HEADERS_ENV": json.dumps({"X-Custom-Token": header_secret, "X-Trace": "ok"}),
        }

        def boom(*args, **kwargs):
            raise AssertionError("network call attempted during dry-run")

        argv = [
            "--task",
            "agent",
            "--dataset",
            "pairs",
            "--split",
            "all",
            "--dataset-file",
            str(self.pair_path),
            "--out-dir",
            str(out),
            "--model",
            "fake-model",
            "--base-url",
            "http://127.0.0.1:9/v1",
            "--api-key-env",
            "FAKE_KEY",
            "--headers-env",
            "HEADERS_ENV",
            "--dry-run",
        ]
        with mock.patch.dict(os.environ, env, clear=False), mock.patch.object(
            secvul_agent, "urlopen", side_effect=boom
        ):
            rc = secvul_agent.main(argv)
        self.assertEqual(rc, 0)
        requests = [
            json.loads(line)
            for line in (out / "dry_run_requests.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual(len(requests), 3)  # 2 detection + 1 repair (pair vulnerable side)
        self.assertTrue(all("authorization_header_omitted" for r in requests))
        manifest = json.loads((out / "dry_run_manifest.json").read_text(encoding="utf-8"))
        self.assertTrue(manifest["dry_run"])
        self.assertTrue(manifest["no_api_calls"])
        self.assertFalse(manifest["api_key_required"])
        self.assertFalse(manifest["authorization_header_included_in_file"])
        self.assertFalse(manifest["config"]["api_key_value_stored"])
        self.assertEqual(
            manifest["config"]["extra_header_names"], ["X-Custom-Token", "X-Trace"]
        )
        text = _all_file_text(out)
        self.assertNotIn(secret, text)
        self.assertNotIn(header_secret, text)
        self.assertIsNone(
            re.search(r"authorization\s*[:=]\s*bearer", text, re.IGNORECASE)
        )
        self.assertNotIn("CVE-2021-9999", text)

    def test_cli_real_detection_against_local_fake_server(self):
        secret = "sk-cli-secret-abcdef123456"
        out = self.root / "cli_out"
        no_vuln = json.dumps(
            {
                "is_vulnerable": False,
                "confidence": 0.75,
                "evidence_lines": [],
                "mechanism": "no guard missing",
                "counterfactual_fix": "",
            }
        )
        with fake_server([(200, _envelope(no_vuln))]) as (url, server):
            argv = [
                "--task",
                "detection",
                "--dataset",
                "independent",
                "--split",
                "all",
                "--dataset-file",
                str(self.ind_path),
                "--out-dir",
                str(out),
                "--model",
                "fake-model",
                "--base-url",
                url,
                "--api-key-env",
                "FAKE_KEY",
                "--header",
                "X-Trace=abc",
                "--no-self-critique",
                "--limit",
                "1",
                "--http-attempts",
                "1",
                "--backoff-base",
                "0",
                "--backoff-cap",
                "0",
            ]
            with mock.patch.dict(os.environ, {"FAKE_KEY": secret}, clear=False):
                rc = secvul_agent.main(argv)
            self.assertEqual(rc, 0)
            self.assertGreaterEqual(len(server.requests), 1)
            self.assertEqual(
                server.requests[0]["headers"]["authorization"], f"Bearer {secret}"
            )
            self.assertEqual(server.requests[0]["headers"]["x-trace"], "abc")
            results = [
                json.loads(line)
                for line in (out / "results.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            self.assertEqual(len(results), 1)
            text = _all_file_text(out)
            self.assertNotIn(secret, text)
            self.assertNotIn("Bearer sk-", text)
            self.assertIsNone(
                re.search(r"authorization\s*[:=]\s*bearer", text, re.IGNORECASE)
            )


if __name__ == "__main__":
    unittest.main()
