"""Composants Streamlit réutilisables."""

from __future__ import annotations

from typing import Callable, TypeVar

import streamlit as st

from aff.theme import apply_theme

T = TypeVar("T")


def init_step_index(session_key: str) -> None:
    if session_key not in st.session_state:
        st.session_state[session_key] = 0


def page_header(eyebrow: str, title: str, subtitle: str) -> None:
    apply_theme()
    st.markdown(
        f'<div class="page-eyebrow">{eyebrow}</div>'
        f'<h1>{title}</h1>'
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True,
    )


def step_navigator(
    steps: list[T],
    session_key: str,
    on_render: Callable[[T, int], None],
) -> int:
    init_step_index(session_key)
    n = len(steps)
    idx = min(st.session_state[session_key], n - 1)
    st.session_state[session_key] = idx

    step = steps[idx]
    title = getattr(step, "title", "")
    pct = int((idx + 1) / n * 100)

    st.markdown(
        f'<div class="progress-track"><div class="progress-fill" style="width:{pct}%"></div></div>',
        unsafe_allow_html=True,
    )

    col_prev, col_info, col_next = st.columns([1, 3, 1])

    with col_prev:
        if st.button("Précédent", key=f"{session_key}_prev", disabled=idx == 0, use_container_width=True):
            st.session_state[session_key] = max(0, idx - 1)
            st.rerun()

    with col_info:
        st.markdown(
            f'<div class="step-index" style="text-align:center">'
            f'<em>{idx + 1:02d}</em> / {n:02d} — {title}</div>',
            unsafe_allow_html=True,
        )

    with col_next:
        if st.button("Suivant", key=f"{session_key}_next", disabled=idx >= n - 1, use_container_width=True):
            st.session_state[session_key] = min(n - 1, idx + 1)
            st.rerun()

    on_render(step, idx)
    return idx


def panel_start(label: str = "") -> None:
    label_html = f'<div class="panel-label">{label}</div>' if label else ""
    st.markdown(f'<div class="panel"><div class="panel-inner">{label_html}', unsafe_allow_html=True)


def panel_end() -> None:
    st.markdown("</div></div>", unsafe_allow_html=True)


def section_label(text: str) -> None:
    st.markdown(f'<div class="section-label">{text}</div>', unsafe_allow_html=True)


def render_step_description(text: str) -> None:
    st.markdown(f'<div class="step-desc">{text}</div>', unsafe_allow_html=True)


def render_domains_table(
    domains: dict[str, list[int]],
    removed: dict[str, list[int]] | None = None,
) -> None:
    section_label("Domaines")
    removed = removed or {}
    for var, vals in domains.items():
        removed_set = set(removed.get(var, []))
        if not vals:
            st.markdown(f'<div class="data-row"><span class="key">{var}</span>  ∅</div>', unsafe_allow_html=True)
        else:
            parts = []
            for v in vals:
                if v in removed_set:
                    parts.append(f'<span class="strike">{v}</span>')
                else:
                    parts.append(str(v))
            st.markdown(
                f'<div class="data-row"><span class="key">{var}</span>  {{{", ".join(parts)}}}</div>',
                unsafe_allow_html=True,
            )


def render_queue(
    queue: list[tuple[str, str]],
    reinserted: list[tuple[str, str]] | None = None,
) -> None:
    section_label("File Q")
    reinserted_set = set(reinserted or [])
    if not queue:
        st.markdown('<div class="data-row">vide</div>', unsafe_allow_html=True)
        return
    for i, (a, b) in enumerate(queue):
        css = "data-row active" if i == 0 else "data-row"
        tag = " · réinséré" if (a, b) in reinserted_set else ""
        st.markdown(f'<div class="{css}">({a}, {b}){tag}</div>', unsafe_allow_html=True)


def render_comparison_table(
    before: dict[str, list[int]],
    after: dict[str, list[int]],
) -> None:
    section_label("Domaines avant / après")
    rows = []
    for var in before:
        b = ", ".join(map(str, before[var])) or "∅"
        a = ", ".join(map(str, after[var])) or "∅"
        rows.append({"Variable": var, "Avant": f"{{{b}}}", "Après": f"{{{a}}}"})
    st.dataframe(rows, hide_index=True, use_container_width=True)


def render_scc_list(sccs: list[list[str]]) -> None:
    section_label("Composantes fortement connexes")
    for i, comp in enumerate(sccs):
        st.markdown(
            f'<div class="data-row"><span class="key">C{i + 1}</span>  {", ".join(comp)}</div>',
            unsafe_allow_html=True,
        )


def render_data_list(label: str, items: list[str]) -> None:
    section_label(label)
    for item in items:
        st.markdown(f'<div class="data-row">{item}</div>', unsafe_allow_html=True)
