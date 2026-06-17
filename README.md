# TP Pruning — Visualisation AC3 & Régin

Application Streamlit de visualisation pas à pas des algorithmes de filtrage.

## Lancement

```bash
pip install -r requirements.txt
streamlit run Home.py
```

## Structure

```
TP Pruning/
├── Home.py              # Point d'entrée
├── pages/               # Une page par exercice
│   ├── 1_AC3.py
│   └── 2_Regin.py
├── modules/             # Algorithmes de calcul
│   ├── ac3.py
│   └── regin.py
└── aff/                 # Logique d'affichage
    ├── theme.py         # Styles et légendes HTML
    ├── ui.py            # Composants Streamlit
    └── visualization.py # Graphes NetworkX + Matplotlib
```

## Technologies

Streamlit · NetworkX · Matplotlib
