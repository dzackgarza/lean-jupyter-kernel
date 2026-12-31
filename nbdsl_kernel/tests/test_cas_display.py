"""Display is an inert projection of committed source and runtime data."""
from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

import pytest

from nbdsl_kernel.cas_display import render_committed, render_inspection

if TYPE_CHECKING:
    from nbdsl_kernel.kernel import NbDslKernel


def plain(result: dict[str, object]) -> str:
    text = result["text/plain"]
    assert isinstance(text, str)
    return text


def latex(result: dict[str, object]) -> str:
    text = result["text/latex"]
    assert isinstance(text, str)
    return text


def definition(convention: str, packet: object, *, has_packet: bool = True,
               source: dict[str, object] | None = None) -> dict[str, Any]:
    return {"name": "a_b", "type": "selected type", "scalarConvention": convention,
            "source": source or {"context": [{"name": "B", "role": "selectedStructure"}]},
            "runtime": {"packet": packet, "hasPacket": has_packet}}


def test_integer_and_rational_display_preserves_source() -> None:
    for convention, packet, value, formula in [
        ("integer", -17, "-17", "-17"),
        ("rational", [-2, 3], "-2/3", r"-\frac{2}{3}"),
        ("rational", [2, 1], "2", "2"),
    ]:
        record = definition(convention, packet)
        result = render_committed({"text/plain": "holds"}, {"cas_definitions": [record]})
        assert result["text/plain"] == f"a_b : selected type = {value}"
        assert formula in latex(result)
        assert r"a\_b" in latex(result)
        assert result["application/vnd.cas.bindings+json"] == [record]


def test_native_two_slot_record_not_rational() -> None:
    record = definition("native", [2, 3])
    result = render_committed({"text/plain": "holds"}, {"cas_definitions": [record]})
    assert "Stored data: [2, 3]" in plain(result)
    assert "text/latex" not in result


def test_no_invented_scalar_or_forced_native_value() -> None:
    for convention, packet, has_packet in [
        ("rational", [2, 4], True),
        ("rational", [1, 0], True),
        ("integer", True, True),
        ("natural", -1, True),
        ("native", None, False),
    ]:
        record = definition(convention, packet, has_packet=has_packet)
        result = render_committed({"text/plain": "holds"}, {"cas_definitions": [record]})
        assert "text/latex" not in result
        assert result["application/vnd.cas.bindings+json"] == [record]


def test_preserves_explicit_inspection_and_user_output() -> None:
    record = definition("integer", 3)
    assert render_committed({"text/plain": "Lean output"}, {}) == {"text/plain": "Lean output"}
    result = render_committed({"text/plain": "holds: P\nselected hypothesis h"},
                              {"cas_definitions": [record]})
    assert plain(result).startswith("holds: P\nselected hypothesis h")
    assert "text/latex" not in result


def test_inspection_separates_types_and_provider_inventory() -> None:
    details: dict[str, object] = {
        "source": {"context": [{"name": "R", "role": "parameter"}],
                   "descriptions": ["Ring"]},
        "runtime": {"hasPacket": False, "availableAtPreparation": False,
                    "completion": {"producer": {"kind": "invocation",
                        "target": {"operation": "op", "input": "typed",
                                   "backend": "backend", "command": "actual-command"}}}},
        "candidates": [
            {"kind": "operation", "name": "multiply", "status": "candidate",
             "type": "R → R", "permittedRegistrationForms": []},
            {"kind": "method", "name": "choose", "status": "unresolved",
             "diagnostic": "missing comparison"},
        ],
    }
    result = render_inspection("x : R", details)
    assert result["application/vnd.cas.binding+json"] is details
    text = plain(result)
    for fragment in ["parameter R : Ring", "Availability at publication: unavailable",
                     "op / typed", "actual-command", "no permitted registration forms",
                     "missing comparison"]:
        assert fragment in text


def test_inspection_uses_actual_routine_frames_without_invented_names() -> None:
    direct = {
        "producer": {"kind": "invocation", "target": {"operation": "op.rings.add"}},
        "routines": [{"requestId": 0, "observations": [
            {"role": "entrypoint", "module": "peer", "qualified_name": "add",
             "source": {"path": "/peer.py", "first_line": 12, "sha256": "a" * 64,
                        "text": "def add(x): return x + 1"},
             "code_sha256": "b" * 64, "documentation": None},
            {"role": "delegated", "module": "engine", "qualified_name": "add",
             "documentation": "Actual routine documentation.", "source": None},
        ]}, {"requestId": 1, "observations": []}]
    }
    inherited = {"producer": {"kind": "invocation"}, "routines": [
        {"requestId": 4, "observations": None}
    ]}
    details: dict[str, object] = {"runtime": {"completions": [direct, inherited]}}
    result = render_inspection("a : ℤ", details)
    text = plain(result)
    for fragment in ["Received request 0", "entrypoint: peer.add", "delegated: engine.add",
                     "/peer.py:12", "a" * 64, "b" * 64,
                     "def add(x): return x + 1", "Actual routine documentation.",
                     "No newly recorded routines in this frame.",
                     "Routine observations were not negotiated."]:
        assert fragment in text
    assert result["application/vnd.cas.binding+json"] is details


def test_display_retains_declared_qualifications_in_plain_and_generated_latex() -> None:
    source: dict[str, object] = {"context": [{"name": "basis"}, {"name": "root"}, {"name": "basis"}]}
    record = definition("rational", [2, 3], source=source)
    record.update(sourceExpression="evaluate(poly, chosen_root)", qualifications=[
        {"binding": {"session": "original", "serial": 4}, "index": 0,
         "name": "basis", "type": "Basis I R M", "value": "original_basis", "selectedTerms": []},
        {"binding": {"session": "original", "serial": 5}, "index": 1,
         "name": "root", "type": "ChosenRoot polynomial", "value": "chosen_root",
         "selectedTerms": [{"role": "category", "expression": "RootCategory polynomial"}]},
    ], selectedTerms=[{"role": "carrier comparison", "expression": "chosen_comparison"}])
    result = render_committed({"text/plain": "holds"}, {"cas_definitions": [record]})
    for text in ["evaluate(poly, chosen_root)", "basis (declaration 1)", "original_basis",
                 "ChosenRoot polynomial", "chosen_root", "RootCategory polynomial",
                 "chosen_comparison"]:
        assert text in plain(result)
        assert text.replace("_", r"\_") in latex(result)
    assert result["application/vnd.cas.bindings+json"] == [record]
    assert record["qualifications"][0]["binding"] == {"session": "original", "serial": 4}


def test_cas_information_is_opt_in_without_hiding_mixed_native_output(
        monkeypatch: pytest.MonkeyPatch) -> None:
    from nbdsl_kernel.protocol import ExecuteReply
    from nbdsl_kernel.rendering import publish_reply

    class Sink:
        _published: set[tuple[str, str, str]]
        iopub_socket = None
        execution_count = 1

        def __init__(self) -> None:
            self.streams: list[tuple[str, str]] = []
            self.responses: list[tuple[str, dict[str, object]]] = []
            self._published = set()

        def _stream(self, name: str, text: str) -> None:
            self.streams.append((name, text))

        def send_response(self, socket: object, kind: str, data: dict[str, object]) -> None:
            self.responses.append((kind, data))

    # The two Unicode characters preceding the command occupy two columns, not
    # their UTF-8 byte lengths. End positions are exclusive, as in native Syntax.
    span = {"start": {"line": 2, "column": 3}, "end": {"line": 2, "column": 17}}
    def diagnostic(message: str, column: int, severity: str = "information",
                   line: int = 2) -> dict[str, object]:
        return {"message": message, "severity": severity, "start": {"line": line, "column": column}}
    reply = ExecuteReply.model_validate({
        "status": "ok", "worker_nonce": "actual-worker", "snapshot": "1", "parent_snapshot": "0",
        "commit": {"transaction_id": "actual-transaction", "output_batch_id": "actual-batch",
                   "profile_sha256": "a" * 64, "result_refs": []},
        "diagnostics": [diagnostic("#check before", 0, line=1),
                        diagnostic("CAS detail", 3), diagnostic("CAS Unicode detail", 4),
                        diagnostic("#eval after", 17), diagnostic("warning", 5, "warning")],
        "sorries": [{"start": {"line": 2, "column": 6}, "goal": "original goal"}],
        "outputs": [{"result_id": "original-result", "mime": {"text/plain": "holds"},
                     "metadata": {"cas_command_span": span}}],
    })
    def publish(target: Sink, batch: ExecuteReply) -> None:
        publish_reply(cast("NbDslKernel", target), batch)

    monkeypatch.delenv("NBDSL_SHOW_INFORMATION", raising=False)
    sink = Sink()
    publish(sink, reply)
    assert sink.streams == [("stdout", "#check before\n"), ("stdout", "#eval after\n"),
                            ("stderr", "warning\n"), ("stderr", "⚠ sorry at 2:6\noriginal goal\n")]
    assert len(sink.responses) == 1
    publish(sink, reply)
    assert len(sink.responses) == 1
    monkeypatch.setenv("NBDSL_SHOW_INFORMATION", "1")
    observed = Sink()
    publish(observed, reply)
    assert ("stdout", "CAS detail\n") in observed.streams
    assert ("stdout", "CAS Unicode detail\n") in observed.streams
    assert len(observed.responses) == 1
    # A missing or malformed span carries no evidence for suppressing information.
    for metadata in ({}, {"cas_command_span": {"start": {"line": True, "column": 3},
                                             "end": span["end"]}}):
        monkeypatch.delenv("NBDSL_SHOW_INFORMATION", raising=False)
        unclassified = reply.model_copy(update={"outputs": [reply.outputs[0].model_copy(update={"metadata": metadata})]})
        visible = Sink()
        publish(visible, unclassified)
        assert ("stdout", "CAS detail\n") in visible.streams
