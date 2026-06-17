"""Exercice 1 — AC3."""

import matplotlib.pyplot as plt
import streamlit as st

from aff.theme import render_ac3_legend_html
from aff.ui import (
    page_header,
    panel_end,
    panel_start,
    render_domains_table,
    render_queue,
    render_step_description,
    section_label,
    step_navigator,
)
from aff.visualization import draw_ac3_step
from modules.ac3 import ac3_default_example

st.set_page_config(page_title="AC3", layout="wide")

page_header(
    "Exercice 01",
    "AC3 — Arc-consistance",
    "Variables X, Y, Z &isin; {1, 2} &nbsp;·&nbsp; Contraintes X &lt; Y et Y = Z",
)

if "ac3_steps" not in st.session_state:
    _, st.session_state.ac3_steps = ac3_default_example()

steps = st.session_state.ac3_steps


def render_step(step, idx: int) -> None:
    col_graph, col_info = st.columns([3, 2], gap="medium")

    with col_graph:
        panel_start("Graphe de contraintes")
        fig = draw_ac3_step(step)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
        st.markdown(render_ac3_legend_html(), unsafe_allow_html=True)
        panel_end()

    with col_info:
        panel_start("Détail de l'étape")
        section_label("Titre")
        st.markdown(f'<div class="data-row active">{step.title}</div>', unsafe_allow_html=True)
        render_step_description(step.description)

        if step.revise_call:
            st.code(step.revise_call, language=None)

        render_queue(step.queue, step.reinserted_arcs)
        render_domains_table(step.domains, step.removed_values)

        if step.step_type == "failure":
            st.error("Domaine vide — problème insatisfiable.")
        elif step.step_type == "final":
            st.success("Réseau arc-consistant.")

        panel_end()


step_navigator(steps, "ac3_step_idx", render_step)
