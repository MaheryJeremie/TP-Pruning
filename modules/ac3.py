"""AC3 avec enregistrement pas à pas pour visualisation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

ConstraintFn = Callable[[str, int, str, int], bool]


@dataclass
class AC3Step:
    step_type: str
    title: str
    description: str
    domains: dict[str, list[int]]
    queue: list[tuple[str, str]]
    current_arc: tuple[str, str] | None = None
    removed_values: dict[str, list[int]] = field(default_factory=dict)
    reinserted_arcs: list[tuple[str, str]] = field(default_factory=list)
    revise_call: str | None = None
    success: bool = True


def _clone_domains(domains: dict[str, set[int]]) -> dict[str, list[int]]:
    return {var: sorted(vals) for var, vals in domains.items()}


def _build_arcs(variables: list[str], constraints: list[tuple[str, str]]) -> list[tuple[str, str]]:
    arcs: list[tuple[str, str]] = []
    for xi, xj in constraints:
        arcs.append((xi, xj))
        arcs.append((xj, xi))
    return arcs


def revise(
    xi: str,
    xj: str,
    domains: dict[str, set[int]],
    constraint_ok: ConstraintFn,
) -> tuple[bool, list[int]]:
    """Retire de D(xi) les valeurs sans support dans D(xj)."""
    removed: list[int] = []
    to_remove = []
    for val_i in domains[xi]:
        supported = any(
            constraint_ok(xi, val_i, xj, val_j) for val_j in domains[xj]
        )
        if not supported:
            to_remove.append(val_i)
    for val in to_remove:
        domains[xi].discard(val)
        removed.append(val)
    return bool(removed), removed


def run_ac3(
    variables: list[str],
    initial_domains: dict[str, set[int]],
    constraints: list[tuple[str, str]],
    constraint_ok: ConstraintFn,
    neighbors: dict[str, list[str]] | None = None,
) -> tuple[dict[str, set[int]] | None, list[AC3Step]]:
    """Exécute AC3 et retourne les domaines finaux + toutes les étapes."""
    domains = {v: set(initial_domains[v]) for v in variables}
    arcs = _build_arcs(variables, constraints)

    if neighbors is None:
        neighbors = {v: [] for v in variables}
        for xi, xj in constraints:
            if xj not in neighbors[xi]:
                neighbors[xi].append(xj)
            if xi not in neighbors[xj]:
                neighbors[xj].append(xi)

    queue: list[tuple[str, str]] = list(arcs)
    steps: list[AC3Step] = []

    steps.append(
        AC3Step(
            step_type="initial",
            title="État initial",
            description=(
                "Graphe de contraintes avec tous les domaines au maximum. "
                f"La file Q contient tous les arcs orientés ({len(queue)} arcs)."
            ),
            domains=_clone_domains(domains),
            queue=list(queue),
        )
    )

    while queue:
        xi, xj = queue.pop(0)

        steps.append(
            AC3Step(
                step_type="process_arc",
                title=f"Traitement de l'arc ({xi}, {xj})",
                description=(
                    f"Extraction de l'arc ({xi}, {xj}) de la file Q. "
                    f"Appel de Revise({xi}, {xj})."
                ),
                domains=_clone_domains(domains),
                queue=list(queue),
                current_arc=(xi, xj),
                revise_call=f"Revise({xi}, {xj})",
            )
        )

        changed, removed = revise(xi, xj, domains, constraint_ok)

        if changed:
            reinserted: list[tuple[str, str]] = []
            if not domains[xi]:
                steps.append(
                    AC3Step(
                        step_type="failure",
                        title="Échec — domaine vide",
                        description=(
                            f"Le domaine D({xi}) est devenu vide après suppression "
                            f"de {removed}. Le problème est insatisfiable."
                        ),
                        domains=_clone_domains(domains),
                        queue=list(queue),
                        current_arc=(xi, xj),
                        removed_values={xi: removed},
                        success=False,
                    )
                )
                return None, steps

            for xk in neighbors[xi]:
                if xk != xj:
                    arc = (xk, xi)
                    queue.append(arc)
                    reinserted.append(arc)

            steps.append(
                AC3Step(
                    step_type="update",
                    title="Suppression & mise à jour",
                    description=(
                        f"Valeurs supprimées de D({xi}) : {removed}. "
                        + (
                            f"Arcs réinsérés dans Q : {reinserted}"
                            if reinserted
                            else "Aucun arc réinséré."
                        )
                    ),
                    domains=_clone_domains(domains),
                    queue=list(queue),
                    current_arc=(xi, xj),
                    removed_values={xi: removed},
                    reinserted_arcs=reinserted,
                )
            )
        else:
            steps.append(
                AC3Step(
                    step_type="no_change",
                    title=f"Aucun changement pour ({xi}, {xj})",
                    description=f"Revise({xi}, {xj}) n'a supprimé aucune valeur.",
                    domains=_clone_domains(domains),
                    queue=list(queue),
                    current_arc=(xi, xj),
                )
            )

    steps.append(
        AC3Step(
            step_type="final",
            title="État final — arc-consistant",
            description="La file Q est vide. Le réseau de contraintes est arc-consistant.",
            domains=_clone_domains(domains),
            queue=[],
            success=True,
        )
    )

    return domains, steps


def ac3_default_example() -> tuple[dict[str, set[int]] | None, list[AC3Step]]:
    """Exemple imposé : X, Y, Z avec X < Y et Y = Z."""
    variables = ["X", "Y", "Z"]
    domains = {"X": {1, 2}, "Y": {1, 2}, "Z": {1, 2}}
    constraints = [("X", "Y"), ("Y", "Z")]

    def constraint_ok(xi: str, vi: int, xj: str, vj: int) -> bool:
        if (xi, xj) == ("X", "Y"):
            return vi < vj
        if (xi, xj) == ("Y", "X"):
            return vj < vi
        if (xi, xj) in {("Y", "Z"), ("Z", "Y")}:
            return vi == vj
        return True

    return run_ac3(variables, domains, constraints, constraint_ok)
