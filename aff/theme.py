"""Thème sombre — contraste renforcé, typographie lisible."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "bg": "#0a0a0b",
    "surface": "#141416",
    "surface_alt": "#101012",
    "surface_raised": "#1a1a1e",
    "border": "#2a2a30",
    "border_strong": "#3f3f48",
    "text": "#fafafa",
    "text_secondary": "#d4d4d8",
    "text_muted": "#a1a1aa",
    "text_dim": "#71717a",
    "accent": "#e4e4e7",
    "matching": "#6ee7b7",
    "possible": "#52525b",
    "removed": "#fca5a5",
    "residual_fwd": "#d4d4d8",
    "highlight": "#ffffff",
    "node_var": "#1e1e22",
    "node_val": "#1e1e22",
    "node_border_var": "#fafafa",
    "node_border_val": "#a1a1aa",
}

CUSTOM_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=IBM+Plex+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', system-ui, sans-serif;
    -webkit-font-smoothing: antialiased;
}}

.stApp {{
    background: {COLORS['bg']};
    color: {COLORS['text']};
}}

.block-container {{
    padding-top: 2.5rem;
    padding-bottom: 4rem;
    max-width: 1140px;
}}

#MainMenu, footer, header[data-testid="stHeader"] {{
    visibility: hidden;
}}

h1 {{
    color: {COLORS['text']} !important;
    font-weight: 600 !important;
    font-size: 2rem !important;
    letter-spacing: -0.03em !important;
}}

h2, h3 {{
    color: {COLORS['text']} !important;
    font-weight: 500 !important;
}}

p, li {{
    color: {COLORS['text_secondary']};
    line-height: 1.7;
    font-size: 0.95rem;
}}

.page-eyebrow {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: {COLORS['text_muted']};
    margin-bottom: 0.6rem;
}}

.page-subtitle {{
    font-size: 1rem;
    color: {COLORS['text_secondary']};
    margin: 0.75rem 0 2rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid {COLORS['border']};
    line-height: 1.65;
}}

.panel {{
    border: 1px solid {COLORS['border']};
    background: {COLORS['surface']};
}}

.panel-inner {{
    padding: 1.5rem 1.75rem;
}}

.panel-label {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {COLORS['text_muted']};
    margin-bottom: 1.25rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid {COLORS['border']};
}}

.step-index {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.85rem;
    color: {COLORS['text_secondary']};
    letter-spacing: 0.03em;
}}

.step-index em {{
    font-style: normal;
    color: {COLORS['text']};
    font-weight: 500;
}}

.progress-track {{
    height: 2px;
    background: {COLORS['border']};
    margin-bottom: 1.75rem;
    border-radius: 1px;
}}

.progress-fill {{
    height: 2px;
    background: {COLORS['text']};
    border-radius: 1px;
}}

.legend {{
    border-top: 1px solid {COLORS['border']};
    padding-top: 1.25rem;
    margin-top: 1.25rem;
}}

.legend-label {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {COLORS['text_muted']};
    margin-bottom: 0.85rem;
}}

.legend-items {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem 2rem;
}}

.legend-item {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    font-size: 0.82rem;
    color: {COLORS['text_secondary']};
}}

.sw {{ width: 28px; height: 2px; flex-shrink: 0; }}
.sw-dash {{ width: 28px; border-top: 2px dashed; flex-shrink: 0; }}
.sw-node {{ width: 10px; height: 10px; border: 1.5px solid {COLORS['text_muted']}; flex-shrink: 0; }}
.sw-node.circ {{ border-radius: 50%; }}
.sw-node.sq {{ border-radius: 2px; }}

.data-row {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.88rem;
    color: {COLORS['text_secondary']};
    padding: 0.55rem 0;
    border-bottom: 1px solid {COLORS['border']};
    line-height: 1.55;
}}

.data-row .key {{
    color: {COLORS['text']};
    font-weight: 500;
}}

.data-row.active {{
    color: {COLORS['text']};
    background: {COLORS['surface_raised']};
    margin: 0 -0.75rem;
    padding: 0.55rem 0.75rem;
}}

.data-row.strike {{
    text-decoration: line-through;
    color: {COLORS['text_dim']};
}}

.section-label {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {COLORS['text_muted']};
    margin: 1.5rem 0 0.65rem;
}}

.step-desc {{
    font-size: 0.92rem;
    color: {COLORS['text_secondary']};
    line-height: 1.7;
    margin: 0.5rem 0 1rem;
}}

.home-intro {{ max-width: 560px; margin-bottom: 3rem; }}
.home-intro p {{ font-size: 1.05rem; color: {COLORS['text_secondary']}; }}

.exercise-list {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1px;
    background: {COLORS['border']};
    border: 1px solid {COLORS['border']};
}}

.exercise-item {{
    background: {COLORS['surface']};
    padding: 1.75rem;
}}

.exercise-item .num {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    color: {COLORS['text_muted']};
    letter-spacing: 0.12em;
    margin-bottom: 0.85rem;
}}

.exercise-item h3 {{
    font-size: 1.1rem !important;
    margin: 0 0 0.6rem !important;
}}

.exercise-item p {{
    font-size: 0.9rem;
    color: {COLORS['text_secondary']};
}}

.exercise-item .spec {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.78rem;
    color: {COLORS['text_muted']};
    margin-top: 1rem;
}}

.rule {{
    border: none;
    border-top: 1px solid {COLORS['border']};
    margin: 2.5rem 0;
}}

.stButton > button {{
    background: {COLORS['surface_raised']} !important;
    border: 1px solid {COLORS['border_strong']} !important;
    border-radius: 2px !important;
    color: {COLORS['text']} !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    padding: 0.55rem 1.5rem !important;
}}

.stButton > button:hover {{
    border-color: {COLORS['text']} !important;
    background: {COLORS['surface']} !important;
}}

.stButton > button:disabled {{ opacity: 0.3 !important; }}

div[data-testid="stSidebar"] {{
    background: {COLORS['bg']};
    border-right: 1px solid {COLORS['border']};
}}

.stCode, code {{
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.88rem !important;
    color: {COLORS['text']} !important;
}}

[data-testid="stDataFrame"] {{
    border: 1px solid {COLORS['border']};
    font-size: 0.88rem;
}}

.stAlert {{
    border-radius: 2px !important;
    border: 1px solid {COLORS['border']} !important;
    background: {COLORS['surface_raised']} !important;
    color: {COLORS['text_secondary']} !important;
}}
</style>
"""


def apply_theme() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def _legend_item(sw: str, label: str) -> str:
    return f'<div class="legend-item">{sw}<span>{label}</span></div>'


def render_regin_legend_html(step_type: str, has_directed: bool = False) -> str:
    c = COLORS
    items = [
        _legend_item(f'<div class="sw" style="background:{c["matching"]}"></div>', "Couplage maximum"),
        _legend_item(f'<div class="sw" style="background:{c["possible"]}"></div>', "Arc possible"),
        _legend_item(f'<div class="sw-dash" style="border-color:{c["removed"]}"></div>', "Arc supprimé"),
    ]
    if has_directed:
        items += [
            _legend_item(f'<div class="sw" style="background:{c["matching"]}"></div>', "Résidu : valeur → variable"),
            _legend_item(f'<div class="sw" style="background:{c["residual_fwd"]}"></div>', "Résidu : variable → valeur"),
        ]
    items += [
        _legend_item('<div class="sw-node circ"></div>', "Nœud variable"),
        _legend_item('<div class="sw-node sq"></div>', "Nœud valeur"),
    ]
    if step_type in ("scc", "filtering"):
        items.append(_legend_item('<div class="sw" style="background:#a1a1aa"></div>', "SCC (Tarjan)"))
    body = "".join(items)
    return f'<div class="legend"><div class="legend-label">Légende des arcs</div><div class="legend-items">{body}</div></div>'


def render_ac3_legend_html() -> str:
    c = COLORS
    items = [
        _legend_item(f'<div class="sw" style="background:{c["possible"]}"></div>', "Arc de contrainte"),
        _legend_item(f'<div class="sw" style="background:{c["highlight"]}"></div>', "Arc en traitement"),
        _legend_item('<div class="sw-node circ"></div>', "Variable et domaine"),
    ]
    body = "".join(items)
    return f'<div class="legend"><div class="legend-label">Légende</div><div class="legend-items">{body}</div></div>'
