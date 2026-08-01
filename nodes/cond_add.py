# Agent-tool-loop slice 4 (PLAN.md) / GAP-1: CondAdd is a mutation-capable node
# that splices identity-demo's Identity into the running graph with a
# CONDITIONAL dispatch edge. The edge fires only when the carried Pulse.text
# equals "fire" — proving a mutation-added edge can carry (and the platform
# compiles + evaluates) a condition, not just src/dst. Before GAP-1,
# mutationcompile stubbed conditions out ("add-only v1: no CEL condition").
"""CondAdd — adds Identity behind a conditional edge (text == "fire")."""
from __future__ import annotations

from gen.axiom_official_mutation_demo_messages_messages_pb2 import Pulse
from gen.axiom_context import AxiomContext

ADDED_PACKAGE = "axiom-official/identity-demo"
ADDED_PACKAGE_VERSION = "0.1.0"


def cond_add(ax: AxiomContext, input: Pulse) -> Pulse:
    try:
        new_iid = ax.mutation.flow.add_node(
            package=ADDED_PACKAGE, version=ADDED_PACKAGE_VERSION, node_name="Identity"
        )
        pos = ax.reflection.flow.position
        # GAP-1: conditional dispatch edge. Identity only fires when the
        # source (this node's) output Pulse.text == "fire".
        ax.mutation.flow.add_edge(
            src_instance=pos.current_instance,
            dst_instance=new_iid,
            condition={"op": "EQ", "field": "text", "value": "fire"},
        )
        ax.log.info("CondAdd emitted conditional MutationBatch", new_iid=new_iid, text=input.text[:40])
    except Exception as exc:  # noqa: BLE001
        ax.log.error("CondAdd mutation buffer failed", error=str(exc))

    out = Pulse()
    out.text = input.text
    return out


__all__ = ["cond_add", "ADDED_PACKAGE", "ADDED_PACKAGE_VERSION"]
