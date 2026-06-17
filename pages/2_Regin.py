"""Exercice 2 — Régin."""

import matplotlib.pyplot as plt
import streamlit as st

from aff.theme import render_regin_legend_html
from aff.ui import (
    page_header,
    panel_end,
    panel_start,
    render_comparison_table,
    render_data_list,
    render_scc_list,
    render_step_description,
    section_label,
    step_navigator,
)
from aff.visualization import draw_regin_step
from modules.regin import regin_default_example

st.set_page_config(page_title="Régin", layout="wide")

page_header(
    "Exercice 02",
    "Régin — AllDifferent",
    "x₁, x₂ ∈ {1, 2} &nbsp;·&nbsp; x₃ ∈ {2, 3} &nbsp;·&nbsp; x₄ ∈ {2, 3, 4, 5}",
)

if "regin_steps" not in st.session_state:
    _, st.session_state.regin_steps = regin_default_example()

steps = st.session_state.regin_steps


def render_step(step, idx: int) -> None:
    col_graph, col_info = st.columns([3, 2], gap="medium")

    with col_graph:
        panel_start("Graphe biparti")
        fig = draw_regin_step(step)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
        st.markdown(
            render_regin_legend_html(step.step_type, has_directed=bool(step.directed_edges)),
            unsafe_allow_html=True,
        )
        panel_end()

    with col_info:
        panel_start("Détail de l'étape")
        section_label("Titre")
        st.markdown(f'<div class="data-row active">{step.title}</div>', unsafe_allow_html=True)
        render_step_description(step.description)

        if step.matching:
            pairs = [f"{x} – {v[1:]}" for x, v in step.matching]
            render_data_list("Couplage maximum", pairs)

        if step.sccs:
            render_scc_list(step.sccs)

        if step.removed_edges:
            arcs = [f"({x}, {v[1:]})" for x, v in step.removed_edges]
            render_data_list("Arcs supprimés", arcs)

        if step.domains_before and step.domains_after:
            render_comparison_table(step.domains_before, step.domains_after)
        elif step.domains:
            section_label("Domaines")
            for var, vals in step.domains.items():
                label = ", ".join(map(str, vals)) if vals else "∅"
                st.markdown(
                    f'<div class="data-row"><span class="key">{var}</span>  {{{label}}}</div>',
                    unsafe_allow_html=True,
                )

        if not step.satisfiable:
            st.error("Couplage incomplet — problème insatisfiable.")

        panel_end()


step_navigator(steps, "regin_step_idx", render_step)
