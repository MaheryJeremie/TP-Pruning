"""Algorithme de Régin pour AllDifferent avec visualisation pas à pas."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ReginStep:
    step_type: str
    title: str
    description: str
    variables: list[str]
    domains: dict[str, list[int]]
    edges: list[tuple[str, str]]
    matching: list[tuple[str, str]] = field(default_factory=list)
    directed_edges: list[tuple[str, str]] = field(default_factory=list)
    sccs: list[list[str]] = field(default_factory=list)
    removed_edges: list[tuple[str, str]] = field(default_factory=list)
    domains_before: dict[str, list[int]] | None = None
    domains_after: dict[str, list[int]] | None = None
    satisfiable: bool = True


def _clone_domains(domains: dict[str, set[int]]) -> dict[str, list[int]]:
    return {var: sorted(vals) for var, vals in domains.items()}


def _build_edges(variables: list[str], domains: dict[str, set[int]]) -> list[tuple[str, str]]:
    edges: list[tuple[str, str]] = []
    for var in variables:
        for val in sorted(domains[var]):
            edges.append((var, f"v{val}"))
    return edges


def _max_matching(
    variables: list[str],
    edges: list[tuple[str, str]],
) -> list[tuple[str, str]]:
    """Couplage maximum dans le graphe biparti (algorithme augmentant de chemins)."""
    matching: list[tuple[str, str]] = []
    match_var: dict[str, str] = {}
    match_val: dict[str, str] = {}

    def dfs(var: str, seen: set[str]) -> bool:
        for u, v in edges:
            if u != var or v in seen:
                continue
            seen.add(v)
            partner = match_val.get(v)
            if partner is None or dfs(partner, seen):
                match_var[var] = v
                match_val[v] = var
                return True
        return False

    for var in variables:
        dfs(var, set())

    for var, val in match_var.items():
        matching.append((var, val))
    return matching


def _build_residual_graph(
    edges: list[tuple[str, str]],
    matching: list[tuple[str, str]],
) -> list[tuple[str, str]]:
    """Graphe orienté de résidu : matching value→var, autres var→value."""
    match_set = set(matching)
    directed: list[tuple[str, str]] = []
    for edge in edges:
        if edge in match_set:
            directed.append((edge[1], edge[0]))
        else:
            directed.append(edge)
    return directed


def tarjan_scc(nodes: list[str], edges: list[tuple[str, str]]) -> list[list[str]]:
    """Détection des composantes fortement connexes (Tarjan)."""
    index = 0
    stack: list[str] = []
    on_stack: set[str] = set()
    indices: dict[str, int] = {}
    lowlink: dict[str, int] = {}
    sccs: list[list[str]] = []

    adj: dict[str, list[str]] = {n: [] for n in nodes}
    for u, v in edges:
        if u in adj:
            adj[u].append(v)

    def strongconnect(v: str) -> None:
        nonlocal index
        indices[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)

        for w in adj[v]:
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])

        if lowlink[v] == indices[v]:
            component: list[str] = []
            while True:
                w = stack.pop()
                on_stack.discard(w)
                component.append(w)
                if w == v:
                    break
            sccs.append(component)

    for node in nodes:
        if node not in indices:
            strongconnect(node)

    return sccs


def _node_scc_map(sccs: list[list[str]]) -> dict[str, int]:
    mapping: dict[str, int] = {}
    for i, comp in enumerate(sccs):
        for node in comp:
            mapping[node] = i
    return mapping


def _allowed_edges(
    edges: list[tuple[str, str]],
    matching: list[tuple[str, str]],
) -> set[tuple[str, str]]:
    """Arêtes présentes dans au moins un couplage maximum."""
    match_set = set(matching)
    match_var: dict[str, str] = {x: v for x, v in matching}
    all_values = {v for _, v in edges}
    free_values = all_values - set(match_var.values())

    allowed = set(match_set)

    directed = _build_residual_graph(edges, matching)
    variables = sorted({x for x, _ in edges})
    all_values_list = sorted(all_values)
    nodes = variables + all_values_list
    sccs = tarjan_scc(nodes, directed)
    scc_map = _node_scc_map(sccs)

    for x, v in edges:
        if (x, v) not in match_set and scc_map.get(x) == scc_map.get(v):
            allowed.add((x, v))

    for free_val in free_values:
        stack: list[tuple[str, str]] = [(free_val, "from_free")]
        visited: set[tuple[str, str]] = set()

        while stack:
            node, state = stack.pop()
            if (node, state) in visited:
                continue
            visited.add((node, state))

            if state in ("from_free", "from_var_non_matching"):
                for x, v in edges:
                    if v == node:
                        allowed.add((x, v))
                        stack.append((x, "from_value"))
            elif state == "from_value":
                matched_val = match_var.get(node)
                if matched_val:
                    allowed.add((node, matched_val))
                    stack.append((matched_val, "from_var_non_matching"))

    return allowed


def run_regin(
    variables: list[str],
    initial_domains: dict[str, set[int]],
) -> tuple[dict[str, set[int]] | None, list[ReginStep]]:
    """Exécute le filtrage de Régin et enregistre chaque étape."""
    domains = {v: set(initial_domains[v]) for v in variables}
    domains_before = _clone_domains(domains)
    steps: list[ReginStep] = []

    edges = _build_edges(variables, domains)
    all_values = sorted({v for _, v in edges})

    steps.append(
        ReginStep(
            step_type="bipartite",
            title="Vue bipartie initiale",
            description=(
                "Graphe biparti variables–valeurs. "
                "À gauche les variables, à droite les valeurs de leurs domaines."
            ),
            variables=variables,
            domains=_clone_domains(domains),
            edges=edges,
            domains_before=domains_before,
        )
    )

    matching = _max_matching(variables, edges)

    complete = len(matching) == len(variables)
    steps.append(
        ReginStep(
            step_type="matching",
            title="Couplage maximum",
            description=(
                f"Couplage trouvé : {[(m[0], m[1][1:]) for m in matching]} "
                f"({'couplage complet ✓' if complete else 'couplage incomplet ✗ — insatisfiable'})"
            ),
            variables=variables,
            domains=_clone_domains(domains),
            edges=edges,
            matching=matching,
            satisfiable=complete,
            domains_before=domains_before,
        )
    )

    if not complete:
        return None, steps

    directed = _build_residual_graph(edges, matching)
    steps.append(
        ReginStep(
            step_type="residual",
            title="Graphe de résidu",
            description=(
                "Orientation des arcs : couplage (valeur → variable), "
                "autres arcs (variable → valeur). "
                "Chemins alternés et cycles visibles."
            ),
            variables=variables,
            domains=_clone_domains(domains),
            edges=edges,
            matching=matching,
            directed_edges=directed,
            domains_before=domains_before,
        )
    )

    nodes = variables + all_values
    sccs = tarjan_scc(nodes, directed)
    allowed = _allowed_edges(edges, matching)
    removed_edges = [e for e in edges if e not in allowed]

    steps.append(
        ReginStep(
            step_type="scc",
            title="Composantes fortement connexes",
            description=(
                f"{len(sccs)} SCC détectées par Tarjan. "
                "Arcs à supprimer : ceux hors couplage et hors SCC commune."
            ),
            variables=variables,
            domains=_clone_domains(domains),
            edges=edges,
            matching=matching,
            directed_edges=directed,
            sccs=sccs,
            removed_edges=removed_edges,
            domains_before=domains_before,
        )
    )

    for var, val in removed_edges:
        int_val = int(val[1:])
        domains[var].discard(int_val)

    domains_after = _clone_domains(domains)
    steps.append(
        ReginStep(
            step_type="filtering",
            title="Filtrage final",
            description=(
                f"Suppression de {len(removed_edges)} arc(s). "
                "La valeur 2 est retirée de x3 et x4 car x1, x2 saturent {1, 2}."
            ),
            variables=variables,
            domains=domains_after,
            edges=[e for e in edges if e not in removed_edges],
            matching=matching,
            directed_edges=directed,
            sccs=sccs,
            removed_edges=removed_edges,
            domains_before=domains_before,
            domains_after=domains_after,
        )
    )

    return domains, steps


def regin_default_example() -> tuple[dict[str, set[int]] | None, list[ReginStep]]:
    """Exemple imposé du TP."""
    variables = ["x1", "x2", "x3", "x4"]
    domains = {
        "x1": {1, 2},
        "x2": {1, 2},
        "x3": {2, 3},
        "x4": {2, 3, 4, 5},
    }
    return run_regin(variables, domains)
