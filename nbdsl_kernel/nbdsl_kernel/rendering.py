"""Jupyter output rendering for worker replies.

Extracted from kernel.py so the adapter stays under the file-size ceiling.
The kernel delegates reply publishing here; the rendering logic owns the
stream/display routing for diagnostics, sorries, and outputs.
"""

from __future__ import annotations

import os
from typing import TYPE_CHECKING

from .protocol import ExecuteReply, Position
from .cas_display import render_committed

if TYPE_CHECKING:
    from .kernel import NbDslKernel


def _cas_information(position: Position, metadata: dict[str, object]) -> bool:
    """Classify only an actual retained native CAS command span.

    Lean and the wire use one-based lines and Unicode code-point columns.
    Missing or malformed metadata never hides a diagnostic.
    """
    span = metadata.get("cas_command_span")
    if not isinstance(span, dict):
        return False
    points = []
    for key in ("start", "end"):
        point = span.get(key)
        if not isinstance(point, dict):
            return False
        line, column = point.get("line"), point.get("column")
        if type(line) is not int or type(column) is not int or line < 1 or column < 0:
            return False
        points.append((line, column))
    start, end = points
    return start < end and start <= (position.line, position.column) < end


def publish_reply(kernel: NbDslKernel, rep: ExecuteReply) -> None:
    """Publish diagnostics, sorries, and outputs for an execute reply."""
    if rep.status != "ok" or rep.commit is None or rep.worker_nonce is None:
        raise ValueError("only a negotiated committed batch may be published")
    show_information = os.environ.get("NBDSL_SHOW_INFORMATION") == "1"
    for diag in rep.diagnostics:
        if diag.severity == "error":
            continue  # errors are published once, as the error output
        if (diag.severity == "information" and not show_information
                and any(_cas_information(diag.start, out.metadata) for out in rep.outputs)):
            continue
        # DSL diagnostics ride this channel with their source position
        # attached — for a notebook cell that position is always the
        # cell itself, so the `line:col:` prefix is pure noise. Emit the
        # message bare, whatever it says.
        text = f"{diag.message}\n"
        kernel._stream("stdout" if diag.severity == "information" else "stderr", text)
    for s in rep.sorries:
        kernel._stream(
            "stderr", f"⚠ sorry at {s.start.line}:{s.start.column}\n{s.goal}\n"
        )
    for i, out in enumerate(rep.outputs):
        identity = (rep.worker_nonce, rep.commit.output_batch_id, out.result_id)
        if identity in kernel._published:
            continue
        data = render_committed(out.data, out.metadata)
        kernel._published.add(identity)
        last = i == len(rep.outputs) - 1
        if last and rep.status == "ok":
            kernel.send_response(
                kernel.iopub_socket,
                "execute_result",
                {
                    "execution_count": kernel.execution_count,
                    "data": data,
                    "metadata": out.metadata,
                },
            )
        else:
            kernel.send_response(
                kernel.iopub_socket,
                "display_data",
                {
                    "data": data,
                    "metadata": out.metadata,
                },
            )
