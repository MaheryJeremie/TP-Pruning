"""Page d'accueil — TP Pruning."""

import streamlit as st

from aff.theme import apply_theme

st.set_page_config(page_title="TP Pruning", layout="wide", initial_sidebar_state="expanded")

apply_theme()

st.markdown(
    """
<div class="home-intro">
    <div class="page-eyebrow">Programmation par Contraintes</div>
    <h1>TP Pruning</h1>
    <p>
        Visualisation pas à pas de deux algorithmes de filtrage.
        Domaines, files d'attente, couplages et composantes fortement connexes.
    </p>
</div>

<div class="exercise-list">
    <div class="exercise-item">
        <div class="num">01 — AC3</div>
        <h3>Arc-consistance</h3>
        <p>File Q, Revise, propagation et réinsertion d'arcs dans la file d'attente.</p>
        <div class="spec">X, Y, Z &isin; &#123;1,2&#125; · X &lt; Y · Y = Z</div>
    </div>
    <div class="exercise-item">
        <div class="num">02 — Régin</div>
        <h3>AllDifferent</h3>
        <p>Couplage maximum, graphe de résidu orienté, filtrage par SCC (Tarjan).</p>
        <div class="spec">x&#8321;,x&#8322; &isin; &#123;1,2&#125; · x&#8323; &isin; &#123;2,3&#125; · x&#8324; &isin; &#123;2,3,4,5&#125;</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown('<hr class="rule">', unsafe_allow_html=True)
st.markdown("**Lancement**")
st.code("streamlit run Home.py", language="bash")
st.caption("Sélectionnez un exercice dans le menu latéral.")
