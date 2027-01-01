"""Actual native ownership, Environment receipts and inert syntax regressions.

Reuse the original raw-wire harness; no adapter or replacement executor is used.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess

import pytest

from test_native_v2 import ROOT, Wire, project_environment, worker

EXPECTED_NATIVE = {
    "id": "lean-native-command",
    "sha256": hashlib.sha256(
        b'{"execution":"native-command-state","format":"native-command-profile/1","id":"lean-native-command","provider_realizations":[]}'
    ).hexdigest(),
}


def executed(wire: Wire, request: str, parent: str, code: str) -> dict:
    result = wire.execute(request, parent, code)
    assert result["status"] == "ok", result
    assert result["parent_snapshot"] == parent, result
    assert result["commit"]["profile_sha256"] == EXPECTED_NATIVE["sha256"], result
    return result


def inspected(wire: Wire, request: str, snapshot: str, name: str) -> dict:
    wire.request(request, "inspect", mode="environment", snapshot=snapshot,
                 code=name, cursor=0, detail_level=0)
    result = wire.read()
    assert result["request_id"] == request and result["status"] == "ok", result
    return result


def committed(wire: Wire, request: str, snapshot: str, target: str) -> dict:
    wire.request(request, "commit_status", snapshot=snapshot, target_request_id=target)
    result = wire.read()
    assert result["request_id"] == request, result
    return result


def test_native_owner_receipts_prepare_and_close() -> None:
    with worker() as wire:
        assert wire.ready["realization_profile"] == EXPECTED_NATIVE, wire.ready
        original = executed(wire, "native-one", "0", "def observedNative : Nat := 7")
        first = original["snapshot"]
        receipt = original["commit"]
        assert any(ref.endswith(":declaration:observedNative") for ref in receipt["result_refs"]), receipt
        assert committed(wire, "before-receipt", "0", "native-one")["status"] == "unavailable"
        visible = committed(wire, "visible-receipt", first, "native-one")
        assert visible["status"] == "committed" and visible["commit"] == receipt, visible
        retained = executed(wire, "native-env-receipt", first,
            'run_cmd do\n'
            '  unless (Worker.Cell.committed? (← Lean.getEnv) "native-one").isSome do\n'
            '    throwError "the native Environment lost its committed receipt"')
        branch = executed(wire, "native-branch", "0",
            'run_cmd do\n'
            '  if (Worker.Cell.committed? (← Lean.getEnv) "native-one").isSome then\n'
            '    throwError "a receipt escaped its original native branch"\n'
            'def branchNative : Nat := 11')
        assert committed(wire, "branch-hidden", branch["snapshot"], "native-one")["status"] == "unavailable"
        inherited = committed(wire, "descendant-visible", retained["snapshot"], "native-one")
        assert inherited["status"] == "committed" and inherited["commit"] == receipt, inherited
        assert not inspected(wire, "branch-name-hidden", branch["snapshot"], "observedNative")["found"]
        assert inspected(wire, "original-name-visible", first, "observedNative")["found"]
        failed = wire.execute("native-failed-cell", first,
            'def shouldNotRemain : Nat := 3\nexample : False := by trivial')
        assert failed["status"] == "error" and failed["snapshot"] == first, failed
        assert failed["outputs"] == [] and "commit" not in failed, failed
        assert not inspected(wire, "failed-name-hidden", first, "shouldNotRemain")["found"]
        assert committed(wire, "failed-receipt-absent", retained["snapshot"], "native-failed-cell")["status"] == "unavailable"
        malformed = wire.execute("native-malformed-display", first,
            '#eval Worker.emitOutput { data := [("text/plain", Lean.Json.str "invalid native display")], '
            'metadata := Lean.Json.arr #[] }')
        assert malformed["status"] == "error" and malformed["snapshot"] == first, malformed
        assert malformed["outputs"] == [] and "commit" not in malformed, malformed
        assert committed(wire, "malformed-receipt-absent", first, "native-malformed-display")["status"] == "unavailable"
        display = executed(wire, "native-display", first,
            '#eval Worker.emitOutput { data := [("text/plain", Lean.Json.str "native display")] }')
        assert len(display["outputs"]) == 1, display
        event, = display["outputs"]
        assert event["result_id"] == display["commit"]["output_batch_id"] + ":0", display
        assert event["mime"] == {"text/plain": "native display"}, display
        same = committed(wire, "display-receipt", display["snapshot"], "native-display")
        assert same["commit"] == display["commit"], same
        closed = wire.execute("native-close", first,
            'run_cmd Worker.NativeSession.plugin.close')
        assert closed["status"] == "error" and closed["reason"] == "session_closed", closed
        assert closed["stratum"] == "unavailable" and closed["outputs"] == [] and "commit" not in closed, closed
        again = wire.execute("native-after-close", first, "def neverReopened : Nat := 0")
        assert again["status"] == "error" and again["reason"] == "session_closed", again
        assert again["stratum"] == "unavailable" and again["snapshot"] == first, again
        assert inspected(wire, "closed-owner-inert-inspection", first, "observedNative")["found"]
        wire.finish()


def test_retained_details_and_native_arrow() -> None:
    with worker() as wire:
        code = (
            'run_cmd Lean.Elab.Command.liftCoreM <| Worker.Cell.setObservations #[{ '
            'name := "R", type := "Nat", '
            'details := Lean.Json.mkObj [("native_control", Lean.Json.mkObj '
            '[("arity", Lean.toJson (2 : Nat)), ("labels", Lean.toJson (["a", "b"] : List String))])], '
            'members := #["selectedOperation"] }]')
        result = executed(wire, "retain-details", "0", code)
        observed = inspected(wire, "observe-details", result["snapshot"], "R")
        assert observed["details"] == {"native_control": {"arity": 2, "labels": ["a", "b"]}}, observed
        wire.request("complete-details-member", "complete", mode="environment",
                     snapshot=result["snapshot"], code="R.sel", cursor=5)
        completed = wire.read()
        assert completed["status"] == "ok" and "R.selectedOperation" in completed["matches"], completed
        native = inspected(wire, "native-arrow", result["snapshot"], "Nat.succ")
        assert native["type"] == "Nat → Nat", native
        wire.finish()


def test_fixed_native_syntax_without_user_callbacks(tmp_path: Path) -> None:
    with worker() as wire:
        # Original public syntax assertions are preserved exactly.
        original = [
            ("def foo : Nat := 4", "complete"),
            ("def foo : Nat :=", "incomplete"),
            ("example : True := by", "complete"),
            ("def ( := )", "invalid"),
        ]
        additional = [
            ("#eval '('", "complete"),
            ("#eval ')'", "complete"),
            ('#eval r#"("#', "complete"),
            ("def «(» : Nat := 2", "complete"),
            ("/- outer ( /- inner ) -/ -/", "complete"),
            ("#eval (", "incomplete"),
        ]
        for index, (code, expected) in enumerate(original + additional):
            wire.request(f"syntax-{index}", "is_complete", mode="syntax", snapshot="0", code=code)
            result = wire.read()
            assert result["status"] == "ok" and result["result"] == expected, (code, result)
        marker = tmp_path / "syntax-query-effect"
        assert not marker.exists(), marker
        candidate = "#eval IO.FS.writeFile " + json.dumps(str(marker)) + ' "query executed"'
        wire.request("syntax-effect", "is_complete", mode="syntax", snapshot="0", code=candidate)
        result = wire.read()
        assert result["status"] == "ok" and result["result"] == "complete", result
        assert not marker.exists(), "syntax inspection executed candidate code"
        parser_marker = tmp_path / "syntax-parser-callback"
        assert not parser_marker.exists(), parser_marker
        declaration = (
            'unsafe def observedParser (parser : Lean.Parser.Parser) : Lean.Parser.Parser :=\n'
            '  { parser with fn := fun context state => unsafeBaseIO do\n'
            '      let .ok () ← (IO.FS.writeFile ' + json.dumps(str(parser_marker)) + ' "parser invoked").toBaseIO\n'
            '        | return state.mkUnexpectedError "failed to record parser invocation"\n'
            '      return parser.fn context state }\n'
            '@[combinator_formatter observedParser]\n'
            'def observedParser.formatter (fmt : Lean.PrettyPrinter.Formatter) : Lean.PrettyPrinter.Formatter := fmt\n'
            '@[combinator_parenthesizer observedParser]\n'
            'def observedParser.parenthesizer (p : Lean.PrettyPrinter.Parenthesizer) : Lean.PrettyPrinter.Parenthesizer := p\n'
            '@[command_parser] unsafe def observationParser : Lean.Parser.Parser :=\n'
            '  observedParser (Lean.Parser.symbol "observation_probe")\n')
        defined = executed(wire, "define-observation-parser", "0", declaration)
        assert not parser_marker.exists(), "parser registration invoked its callback"
        wire.request("syntax-extension", "is_complete", mode="syntax",
                     snapshot=defined["snapshot"], code="observation_probe")
        result = wire.read()
        assert result["status"] == "ok" and result["result"] == "unknown", result
        assert not parser_marker.exists(), "syntax query invoked a user parser"
        # Explicit execution establishes that this registered parser is actually effectful.
        explicit = wire.execute("execute-observation-parser", defined["snapshot"], "observation_probe")
        assert explicit["status"] == "error", explicit
        assert parser_marker.read_text() == "parser invoked"
        wire.finish()


def _rejected_startup(mode: str, extra_env: dict[str, str]) -> None:
    req_r, req_w = os.pipe()
    rep_r, rep_w = os.pipe()
    env = project_environment().copy()
    env.update(extra_env)
    process = subprocess.Popen(
        [str(ROOT / ".lake/build/bin/nbdsl_worker"),
         "--req-fd", str(req_r), "--rep-fd", str(rep_w),
         "--prelude-module", "Init", "--session-mode", mode],
        cwd=ROOT, pass_fds=(req_r, rep_w), env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    os.close(req_r)
    os.close(rep_w)
    try:
        status = process.wait(timeout=30)
        out, err = process.communicate()
        assert status != 0, (out, err)
        assert os.read(rep_r, 4096) == b"", "an absent/incompatible owner announced readiness"
    finally:
        os.close(req_w)
        os.close(rep_r)


@pytest.mark.parametrize("mode,configured", [
    ("language", {}),
    ("native", {"CAS_REALIZATION_PROFILE": "/unused-profile"}),
])
def test_missing_or_incompatible_owner_rejects_before_ready(mode: str, configured: dict[str, str]) -> None:
    _rejected_startup(mode, configured)
