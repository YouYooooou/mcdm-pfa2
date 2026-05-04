from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src_py"))

from mcdm import DEFAULT_CRITERIA, DEFAULT_TECHNOLOGIES
from mcdm.ahp import ahp_from_pairwise
from mcdm.data import DOCUMENT_SYNTHESIS, SCENARIO_PRESETS, weights_to_pairwise
from mcdm.export import ranking_to_csv, ranking_to_pdf
from mcdm.topsis import topsis


st.set_page_config(
    page_title="Selection reseau IoT - AHP TOPSIS",
    page_icon="",
    layout="wide",
)


def init_state() -> None:
    if "criteria" not in st.session_state:
        st.session_state.criteria = DEFAULT_CRITERIA.copy()
    if "decision_matrix" not in st.session_state:
        st.session_state.decision_matrix = DEFAULT_TECHNOLOGIES.copy()
    if "scenario" not in st.session_state:
        st.session_state.scenario = "Ville intelligente"


def normalize_weights(weights: dict[str, float], criteria: list[str]) -> np.ndarray:
    values = np.array([float(weights.get(criterion, 0.0)) for criterion in criteria], dtype=float)
    if np.isclose(values.sum(), 0):
        values = np.ones(len(criteria), dtype=float)
    return values / values.sum()


def scenario_weights(scenario: str, criteria: list[str]) -> dict[str, float]:
    preset = SCENARIO_PRESETS[scenario]["weights"]
    return {criterion: float(preset.get(criterion, 0.04)) for criterion in criteria}


def build_constraints_ui(matrix: pd.DataFrame, scenario: str) -> dict[str, float | None]:
    preset_constraints = SCENARIO_PRESETS[scenario].get("constraints", {})
    st.caption("Les contraintes servent de filtre de faisabilite avant TOPSIS.")
    use_constraints = st.toggle("Activer les contraintes du scenario", value=True)
    constraints: dict[str, float | None] = {}
    if not use_constraints:
        return constraints

    cols = st.columns(2)
    configurable = {
        "Portee": ("min", "Portee minimale"),
        "Debit": ("min", "Debit minimal"),
        "Latence": ("max", "Latence maximale"),
        "Consommation energie": ("max", "Consommation maximale"),
        "Securite": ("min", "Securite minimale"),
        "Mobilite": ("min", "Mobilite minimale"),
    }
    for index, (criterion, (_, label)) in enumerate(configurable.items()):
        if criterion not in matrix.columns:
            continue
        series = matrix[criterion].astype(float)
        default = float(preset_constraints.get(criterion, series.median()))
        minimum = float(series.min())
        maximum = float(series.max())
        if np.isclose(minimum, maximum):
            constraints[criterion] = default
            continue
        with cols[index % 2]:
            constraints[criterion] = st.slider(
                label,
                min_value=minimum,
                max_value=maximum,
                value=float(np.clip(default, minimum, maximum)),
                step=(maximum - minimum) / 100,
                format="%.4f" if maximum < 1 else "%.2f",
            )
    return constraints


def apply_constraints(
    matrix: pd.DataFrame,
    criteria_meta: pd.DataFrame,
    constraints: dict[str, float | None],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    if not constraints:
        return matrix, pd.DataFrame()

    failures = []
    keep = pd.Series(True, index=matrix.index)
    for criterion, threshold in constraints.items():
        if threshold is None or criterion not in matrix.columns:
            continue
        kind = criteria_meta.loc[criterion, "Type"]
        values = matrix[criterion].astype(float)
        if kind == "benefit":
            ok = values >= float(threshold)
            rule = f">= {threshold:.3g}"
        else:
            ok = values <= float(threshold)
            rule = f"<= {threshold:.3g}"
        for alternative in matrix.index[~ok]:
            failures.append(
                {
                    "Technologie": alternative,
                    "Critere": criterion,
                    "Valeur": values.loc[alternative],
                    "Contrainte": rule,
                }
            )
        keep &= ok

    rejected = pd.DataFrame(failures)
    return matrix.loc[keep], rejected


def draw_ranking_chart(ranking: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ordered = ranking.sort_values("Score TOPSIS", ascending=True)
    colors = ["#d55e00" if rank != 1 else "#009e73" for rank in ordered["Rang"]]
    ax.barh(ordered.index, ordered["Score TOPSIS"], color=colors)
    ax.set_xlabel("Coefficient de proximite TOPSIS")
    ax.set_xlim(0, 1)
    ax.grid(axis="x", alpha=0.22)
    for i, value in enumerate(ordered["Score TOPSIS"]):
        ax.text(min(value + 0.015, 0.97), i, f"{value:.3f}", va="center")
    fig.tight_layout()
    return fig


def contribution_table(result, alternative: str) -> pd.DataFrame:
    weighted = result.weighted_matrix
    positive_gap = ((weighted.loc[alternative] - result.ideal_positive) ** 2).sort_values()
    negative_gap = ((weighted.loc[alternative] - result.ideal_negative) ** 2).sort_values(ascending=False)
    strengths = positive_gap.head(4).index
    weaknesses = positive_gap.tail(4).index[::-1]
    return pd.DataFrame(
        {
            "Proche de l'ideal": [criterion in strengths for criterion in weighted.columns],
            "Eloigne de l'ideal": [criterion in weaknesses for criterion in weighted.columns],
            "Ecart ideal +": positive_gap.reindex(weighted.columns),
            "Ecart ideal -": negative_gap.reindex(weighted.columns),
        },
        index=weighted.columns,
    )


def scenario_summary_cards(ranking: pd.DataFrame, matrix: pd.DataFrame, best: str) -> None:
    cols = st.columns(4)
    cols[0].metric("Meilleur reseau", best)
    cols[1].metric("Score TOPSIS", f"{ranking.loc[best, 'Score TOPSIS']:.3f}")
    cols[2].metric("Alternatives retenues", len(matrix))
    second = ranking.index[1] if len(ranking) > 1 else "-"
    delta = ranking.loc[best, "Score TOPSIS"] - ranking.iloc[1]["Score TOPSIS"] if len(ranking) > 1 else 0
    cols[3].metric("Concurrent direct", second, f"+{delta:.3f}")


init_state()

st.title("Assistant de choix du meilleur reseau IoT")
st.write(
    "Choisis un scenario, ajuste les criteres, impose des contraintes terrain, puis compare "
    "les technologies IoT avec AHP pour les poids et TOPSIS pour le classement."
)

with st.expander("Base documentaire utilisee", expanded=False):
    for item in DOCUMENT_SYNTHESIS:
        st.markdown(f"- {item}")
    st.caption(
        "Les valeurs initiales sont des ordres de grandeur modifiables: elles servent a lancer "
        "la simulation, pas a remplacer une fiche constructeur."
    )

scenario = st.selectbox(
    "Scenario d'application",
    options=list(SCENARIO_PRESETS),
    index=list(SCENARIO_PRESETS).index(st.session_state.scenario),
)
st.session_state.scenario = scenario
preset = SCENARIO_PRESETS[scenario]
st.info(preset["description"])

available_criteria = list(st.session_state.criteria["Critere"])
default_criteria = [criterion for criterion in preset["criteria"] if criterion in available_criteria]

setup_col, data_col = st.columns([0.95, 1.25])
with setup_col:
    st.subheader("1. Criteres et priorites")
    selected_criteria = st.multiselect(
        "Criteres d'evaluation",
        options=available_criteria,
        default=default_criteria,
    )
    if len(selected_criteria) < 2:
        st.warning("Choisir au moins deux criteres.")
        st.stop()

    criteria_meta = st.session_state.criteria.set_index("Critere").loc[selected_criteria]
    weight_mode = st.radio(
        "Mode de ponderation",
        ["Scenario", "Curseurs libres", "AHP Saaty"],
        horizontal=True,
    )

    base_weights = scenario_weights(scenario, selected_criteria)
    if weight_mode == "Curseurs libres":
        raw_weights = {}
        for criterion in selected_criteria:
            raw_weights[criterion] = st.slider(
                criterion,
                min_value=0,
                max_value=100,
                value=int(round(base_weights.get(criterion, 0.05) * 100)),
            )
        weights = normalize_weights(raw_weights, selected_criteria)
        pairwise = weights_to_pairwise(selected_criteria, dict(zip(selected_criteria, weights)))
        ahp_result = ahp_from_pairwise(pairwise)
    elif weight_mode == "AHP Saaty":
        st.caption("Compare chaque critere avec les autres; le ratio CR controle la coherence.")
        pairwise = weights_to_pairwise(selected_criteria, base_weights)
        edited = pairwise.copy()
        for i in range(len(selected_criteria)):
            for j in range(i + 1, len(selected_criteria)):
                label = f"{selected_criteria[i]} / {selected_criteria[j]}"
                current = float(pairwise[i, j])
                value = st.slider(label, 1 / 9, 9.0, current, 0.25)
                edited[i, j] = value
                edited[j, i] = 1 / value
        ahp_result = ahp_from_pairwise(edited)
        weights = ahp_result.weights
    else:
        weights = normalize_weights(base_weights, selected_criteria)
        pairwise = weights_to_pairwise(selected_criteria, dict(zip(selected_criteria, weights)))
        ahp_result = ahp_from_pairwise(pairwise)

    weights_df = pd.DataFrame(
        {
            "Poids": weights,
            "Type": criteria_meta["Type"].values,
            "Unite": criteria_meta["Unite"].values,
        },
        index=selected_criteria,
    ).sort_values("Poids", ascending=False)
    st.dataframe(weights_df.style.format({"Poids": "{:.3f}"}), use_container_width=True)
    st.metric("Consistency Ratio AHP", f"{ahp_result.cr:.4f}", "OK" if ahp_result.is_consistent else "A reviser")

with data_col:
    st.subheader("2. Technologies et donnees")
    selected_alternatives = st.multiselect(
        "Technologies candidates",
        options=list(st.session_state.decision_matrix.index),
        default=list(st.session_state.decision_matrix.index),
    )
    if len(selected_alternatives) < 2:
        st.warning("Choisir au moins deux technologies.")
        st.stop()

    matrix = st.session_state.decision_matrix.loc[selected_alternatives, selected_criteria]
    edited_matrix = st.data_editor(
        matrix,
        use_container_width=True,
        num_rows="fixed",
        key=f"decision-editor-{scenario}",
    )
    with st.expander("Voir la definition des criteres"):
        st.dataframe(criteria_meta, use_container_width=True)

st.subheader("3. Contraintes terrain")
constraints = build_constraints_ui(edited_matrix, scenario)
filtered_matrix, rejected = apply_constraints(edited_matrix, criteria_meta, constraints)

if not rejected.empty:
    with st.expander("Technologies ecartees par contraintes", expanded=True):
        st.dataframe(rejected, use_container_width=True)

if len(filtered_matrix) < 2:
    st.error(
        "Moins de deux technologies restent faisables. Relache une contrainte ou ajoute des alternatives "
        "pour pouvoir calculer TOPSIS."
    )
    st.stop()

st.subheader("4. Resultat TOPSIS")
criteria_types = criteria_meta["Type"].to_dict()
topsis_result = topsis(filtered_matrix, weights, criteria_types)
ranking = topsis_result.ranking
best = ranking.index[0]

scenario_summary_cards(ranking, filtered_matrix, best)
st.success(f"Solution recommandee pour '{scenario}': {best}.")

results_col, chart_col = st.columns([1, 1])
with results_col:
    st.dataframe(ranking.style.format("{:.4f}"), use_container_width=True)
    st.download_button(
        "Exporter CSV",
        ranking_to_csv(ranking),
        file_name="classement_iot_ahp_topsis.csv",
        mime="text/csv",
    )

with chart_col:
    fig = draw_ranking_chart(ranking)
    st.pyplot(fig, clear_figure=False)
    st.download_button(
        "Exporter PDF",
        ranking_to_pdf(ranking, fig),
        file_name="rapport_iot_ahp_topsis.pdf",
        mime="application/pdf",
    )

with st.expander("Pourquoi ce resultat ?", expanded=True):
    selected_result = st.selectbox("Analyser une technologie", list(ranking.index), index=0)
    contribution = contribution_table(topsis_result, selected_result)
    st.dataframe(contribution.style.format({"Ecart ideal +": "{:.6f}", "Ecart ideal -": "{:.6f}"}), use_container_width=True)
    strengths = contribution[contribution["Proche de l'ideal"]].index.tolist()
    weaknesses = contribution[contribution["Eloigne de l'ideal"]].index.tolist()
    st.markdown(f"**Forces principales:** {', '.join(strengths) if strengths else 'aucune dominante'}.")
    st.markdown(f"**Points faibles:** {', '.join(weaknesses) if weaknesses else 'aucun dominant'}.")

with st.expander("Details de calcul TOPSIS"):
    tab1, tab2, tab3 = st.tabs(["Normalisation", "Matrice ponderee", "Solutions ideales"])
    with tab1:
        st.dataframe(topsis_result.normalized_matrix.style.format("{:.6f}"), use_container_width=True)
    with tab2:
        st.dataframe(topsis_result.weighted_matrix.style.format("{:.6f}"), use_container_width=True)
    with tab3:
        ideals = pd.DataFrame(
            {
                "Ideale positive": topsis_result.ideal_positive,
                "Ideale negative": topsis_result.ideal_negative,
            }
        )
        st.dataframe(ideals.style.format("{:.6f}"), use_container_width=True)

with st.expander("Analyse de sensibilite"):
    criterion = st.selectbox("Critere a perturber", selected_criteria)
    variation = st.slider("Variation du poids (%)", -70, 70, 15, step=5)
    varied_weights = weights.copy()
    idx = selected_criteria.index(criterion)
    varied_weights[idx] *= 1 + variation / 100
    varied_weights = varied_weights / varied_weights.sum()
    varied = topsis(filtered_matrix, varied_weights, criteria_types).ranking
    comparison = pd.DataFrame(
        {
            "Score initial": ranking["Score TOPSIS"],
            "Rang initial": ranking["Rang"],
            "Score modifie": varied["Score TOPSIS"],
            "Rang modifie": varied["Rang"],
        }
    ).sort_values("Rang modifie")
    st.dataframe(
        comparison.style.format({"Score initial": "{:.4f}", "Score modifie": "{:.4f}"}),
        use_container_width=True,
    )
