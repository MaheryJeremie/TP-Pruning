"""Rendu NetworkX + Matplotlib."""

from __future__ import annotations

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from aff.theme import COLORS
from modules.ac3 import AC3Step

AC3_CONSTRAINT_ARCS = [
    ("X", "Y", "X < Y"),
    ("Y", "Z", "Y = Z"),
]

SCC_BORDERS = ["#fafafa", "#d4d4d8", "#a1a1aa", "#71717a", "#52525b", "#3f3f46"]

plt.rcParams.update({
    "figure.facecolor": COLORS["surface"],
    "axes.facecolor": COLORS["surface_alt"],
    "text.color": COLORS["text"],
    "font.family": "sans-serif",
})


def _domain_label(var: str, domains: dict[str, list[int]]) -> str:
    vals = domains.get(var, [])
    inner = ", ".join(map(str, vals)) if vals else "∅"
    return f"{var}\n{{{inner}}}"


def _legend(ax, handles: list, ncol: int = 3) -> None:
    ax.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.02),
        ncol=ncol,
        frameon=True,
        facecolor=COLORS["surface_raised"],
        edgecolor=COLORS["border"],
        fontsize=9,
        labelcolor=COLORS["text_secondary"],
        handlelength=2.5,
        columnspacing=1.8,
    )


def draw_ac3_step(step: AC3Step) -> Figure:
    G = nx.DiGraph()
    for var in step.domains:
        G.add_node(var, label=_domain_label(var, step.domains))
    for src, tgt, label in AC3_CONSTRAINT_ARCS:
        G.add_edge(src, tgt, label=label)

    pos = {"X": (0, 0), "Y": (1.6, 1), "Z": (1.6, -1)}

    fig, ax = plt.subplots(figsize=(8.5, 6))
    fig.patch.set_facecolor(COLORS["surface"])
    ax.set_facecolor(COLORS["surface_alt"])

    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color=COLORS["node_var"],
        node_size=3200,
        edgecolors=COLORS["node_border_var"],
        linewidths=2,
    )
    nx.draw_networkx_labels(
        G, pos, ax=ax,
        labels={n: G.nodes[n]["label"] for n in G.nodes},
        font_size=10, font_color=COLORS["text"], font_weight="600",
    )

    edge_colors, edge_widths = [], []
    for u, v in G.edges:
        if step.current_arc == (u, v):
            edge_colors.append(COLORS["highlight"])
            edge_widths.append(3)
        else:
            edge_colors.append(COLORS["possible"])
            edge_widths.append(1.8)

    nx.draw_networkx_edges(
        G, pos, ax=ax, edge_color=edge_colors, width=edge_widths,
        arrows=True, arrowsize=20, arrowstyle="-|>",
        connectionstyle="arc3,rad=0.1",
        min_source_margin=22, min_target_margin=22,
    )
    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=nx.get_edge_attributes(G, "label"),
        ax=ax, font_size=9, font_color=COLORS["text"],
        bbox=dict(
            boxstyle="square,pad=0.3",
            facecolor=COLORS["surface_raised"],
            edgecolor=COLORS["border"],
        ),
    )

    _legend(ax, [
        Line2D([0], [0], color=COLORS["possible"], lw=2, label="Contrainte"),
        Line2D([0], [0], color=COLORS["highlight"], lw=3, label="En traitement"),
        Patch(facecolor=COLORS["node_var"], edgecolor=COLORS["node_border_var"], label="Variable"),
    ])

    ax.set_title(step.title, color=COLORS["text"], fontsize=13, fontweight="600", pad=14)
    ax.axis("off")
    fig.tight_layout()
    fig.subplots_adjust(bottom=0.13)
    return fig


def _classify_edge(u, v, variables, matching_set, removed_set, directed):
    pair = (u, v) if u in variables else (v, u)
    if pair in matching_set:
        return COLORS["matching"], 2.5 if directed else 2.8, "solid"
    if pair in removed_set:
        return COLORS["removed"], 1.8, "dashed"
    if directed and u in variables:
        return COLORS["residual_fwd"], 1.8, "solid"
    return COLORS["possible"], 1.8, "solid"


def draw_regin_step(step) -> Figure:
    variables = step.variables
    all_values = sorted({v for _, v in step.edges}, key=lambda x: int(x[1:]))
    directed = bool(step.directed_edges)

    G = nx.DiGraph() if directed else nx.Graph()
    var_pos = {v: (0, i) for i, v in enumerate(reversed(variables))}
    val_pos = {v: (2.2, i) for i, v in enumerate(reversed(all_values))}
    pos = {**var_pos, **val_pos}

    scc_map: dict[str, int] = {}
    if step.sccs:
        for i, comp in enumerate(step.sccs):
            for node in comp:
                scc_map[node] = i

    for var in variables:
        dom = step.domains.get(var, [])
        G.add_node(var, kind="var", label=f"{var}\n{{{', '.join(map(str, dom))}}}")
    for val in all_values:
        G.add_node(val, kind="value", label=val[1:])

    matching_set = set(map(tuple, step.matching)) if step.matching else set()
    removed_set = set(map(tuple, step.removed_edges)) if step.removed_edges else set()
    for u, v in (step.directed_edges if directed else step.edges):
        G.add_edge(u, v)

    fig, ax = plt.subplots(figsize=(10, 7))
    fig.patch.set_facecolor(COLORS["surface"])
    ax.set_facecolor(COLORS["surface_alt"])

    var_nodes = [n for n in G.nodes if G.nodes[n].get("kind") == "var"]
    val_nodes = [n for n in G.nodes if G.nodes[n].get("kind") == "value"]

    def border(n, default):
        return SCC_BORDERS[scc_map[n] % len(SCC_BORDERS)] if n in scc_map else default

    nx.draw_networkx_nodes(G, pos, nodelist=var_nodes, ax=ax,
        node_color=COLORS["node_var"], node_shape="o", node_size=2600,
        edgecolors=[border(n, COLORS["node_border_var"]) for n in var_nodes], linewidths=2)
    nx.draw_networkx_nodes(G, pos, nodelist=val_nodes, ax=ax,
        node_color=COLORS["node_val"], node_shape="s", node_size=1800,
        edgecolors=[border(n, COLORS["node_border_val"]) for n in val_nodes], linewidths=2)
    nx.draw_networkx_labels(G, pos, ax=ax,
        labels={n: G.nodes[n]["label"] for n in G.nodes},
        font_size=9.5, font_color=COLORS["text"], font_weight="600")

    style_groups: dict[str, list] = {"solid": [], "dashed": []}
    cw: dict = {}
    for u, v in G.edges:
        c, w, s = _classify_edge(u, v, variables, matching_set, removed_set, directed)
        cw[(u, v)] = (c, w, s)
        style_groups[s].append((u, v))

    for style, edges in style_groups.items():
        if not edges:
            continue
        kw = dict(edge_color=[cw[e][0] for e in edges], width=[cw[e][1] for e in edges], style=style)
        if directed:
            kw.update(arrows=True, arrowsize=16, arrowstyle="-|>", connectionstyle="arc3,rad=0.05",
                      min_source_margin=18, min_target_margin=18)
        else:
            kw["arrows"] = False
        nx.draw_networkx_edges(G, pos, edgelist=edges, ax=ax, **kw)

    ax.text(-0.12, max(p[1] for p in var_pos.values()) + 0.55, "Variables",
            fontsize=9, color=COLORS["text_muted"], fontweight="500", ha="left")
    ax.text(2.08, max(p[1] for p in val_pos.values()) + 0.55, "Valeurs",
            fontsize=9, color=COLORS["text_muted"], fontweight="500", ha="left")

    handles = [
        Line2D([0], [0], color=COLORS["matching"], lw=2.5, label="Couplage"),
        Line2D([0], [0], color=COLORS["possible"], lw=1.8, label="Possible"),
        Line2D([0], [0], color=COLORS["removed"], lw=1.8, linestyle="--", label="Supprimé"),
        Patch(facecolor=COLORS["node_var"], edgecolor=COLORS["node_border_var"], label="Variable"),
        Patch(facecolor=COLORS["node_val"], edgecolor=COLORS["node_border_val"], label="Valeur"),
    ]
    if directed:
        handles.insert(3, Line2D([0], [0], color=COLORS["residual_fwd"], lw=1.8, label="Résidu var→v"))
    _legend(ax, handles, ncol=3)

    ax.set_title(step.title, color=COLORS["text"], fontsize=13, fontweight="600", pad=14)
    ax.axis("off")
    fig.tight_layout()
    fig.subplots_adjust(bottom=0.15)
    return fig
