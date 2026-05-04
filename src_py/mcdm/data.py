"""Default IoT decision data for the AHP-TOPSIS simulator.

The values are practical engineering approximations synthesized from the
supplied report and IoT survey papers. They are deliberately exposed in the UI
so the user can adapt them to a specific deployment context.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


DEFAULT_CRITERIA = pd.DataFrame(
    [
        {
            "Critere": "Consommation energie",
            "Type": "cost",
            "Unite": "score 1-10",
            "Description": "Charge energetique cotee de 1 tres faible a 10 tres forte.",
            "Source documentaire": "Rapport PFA + surveys IoT: reseaux LPWAN et courtes portees.",
        },
        {
            "Critere": "Portee",
            "Type": "benefit",
            "Unite": "km",
            "Description": "Couverture typique exploitable en conditions IoT.",
            "Source documentaire": "Comparaison long-range, short-range, LPWAN et cellulaires.",
        },
        {
            "Critere": "Debit",
            "Type": "benefit",
            "Unite": "Mbps",
            "Description": "Debit applicatif indicatif; utile pour images, audio ou mises a jour.",
            "Source documentaire": "Articles IoT: data rate/throughput comme metrique principale.",
        },
        {
            "Critere": "Latence",
            "Type": "cost",
            "Unite": "ms",
            "Description": "Delai typique; critique pour sante, industrie et alertes.",
            "Source documentaire": "Surveys IoT: latency, QoS et contraintes applicatives.",
        },
        {
            "Critere": "Cout",
            "Type": "cost",
            "Unite": "score 1-10",
            "Description": "Cout relatif de modules, abonnement, infrastructure et exploitation.",
            "Source documentaire": "Documents IoT: low-cost devices, bandes libres/licenciees.",
        },
        {
            "Critere": "Securite",
            "Type": "benefit",
            "Unite": "score 1-10",
            "Description": "Capacite de securisation, authentification et controle reseau.",
            "Source documentaire": "Smart city et healthcare: securite et confiance du systeme.",
        },
        {
            "Critere": "Scalabilite",
            "Type": "benefit",
            "Unite": "score 1-10",
            "Description": "Aptitude a supporter beaucoup d'objets et une grande zone.",
            "Source documentaire": "Surveys IoT: network size, densite et passage a l'echelle.",
        },
        {
            "Critere": "Mobilite",
            "Type": "benefit",
            "Unite": "score 1-10",
            "Description": "Support des objets mobiles et du suivi multi-zone.",
            "Source documentaire": "LoRaWAN, NB-IoT, LTE-M: mobilite et services operateur.",
        },
        {
            "Critere": "Fiabilite QoS",
            "Type": "benefit",
            "Unite": "score 1-10",
            "Description": "Robustesse, disponibilite, QoS et maturite d'exploitation.",
            "Source documentaire": "MCDM durable/sante: qualite de service et risque operationnel.",
        },
    ]
)


DEFAULT_TECHNOLOGIES = pd.DataFrame(
    {
        "Consommation energie": {
            "Wi-Fi": 7.5,
            "BLE": 1.2,
            "ZigBee": 2.0,
            "LoRaWAN": 1.4,
            "Sigfox": 1.1,
            "NB-IoT": 3.2,
            "LTE-M": 4.0,
            "6LoWPAN": 2.2,
        },
        "Portee": {
            "Wi-Fi": 0.10,
            "BLE": 0.05,
            "ZigBee": 0.10,
            "LoRaWAN": 15.0,
            "Sigfox": 30.0,
            "NB-IoT": 10.0,
            "LTE-M": 10.0,
            "6LoWPAN": 0.10,
        },
        "Debit": {
            "Wi-Fi": 150.0,
            "BLE": 1.0,
            "ZigBee": 0.25,
            "LoRaWAN": 0.05,
            "Sigfox": 0.0001,
            "NB-IoT": 0.20,
            "LTE-M": 1.0,
            "6LoWPAN": 0.25,
        },
        "Latence": {
            "Wi-Fi": 20.0,
            "BLE": 15.0,
            "ZigBee": 30.0,
            "LoRaWAN": 1000.0,
            "Sigfox": 6000.0,
            "NB-IoT": 1500.0,
            "LTE-M": 80.0,
            "6LoWPAN": 60.0,
        },
        "Cout": {
            "Wi-Fi": 3.0,
            "BLE": 2.0,
            "ZigBee": 3.0,
            "LoRaWAN": 4.0,
            "Sigfox": 5.0,
            "NB-IoT": 6.5,
            "LTE-M": 7.0,
            "6LoWPAN": 4.0,
        },
        "Securite": {
            "Wi-Fi": 7.0,
            "BLE": 6.0,
            "ZigBee": 6.5,
            "LoRaWAN": 7.0,
            "Sigfox": 6.0,
            "NB-IoT": 8.5,
            "LTE-M": 8.5,
            "6LoWPAN": 6.5,
        },
        "Scalabilite": {
            "Wi-Fi": 4.0,
            "BLE": 5.0,
            "ZigBee": 7.0,
            "LoRaWAN": 9.0,
            "Sigfox": 8.0,
            "NB-IoT": 9.0,
            "LTE-M": 8.0,
            "6LoWPAN": 7.0,
        },
        "Mobilite": {
            "Wi-Fi": 4.0,
            "BLE": 4.0,
            "ZigBee": 3.0,
            "LoRaWAN": 6.0,
            "Sigfox": 4.0,
            "NB-IoT": 8.0,
            "LTE-M": 9.0,
            "6LoWPAN": 4.0,
        },
        "Fiabilite QoS": {
            "Wi-Fi": 7.0,
            "BLE": 5.5,
            "ZigBee": 6.5,
            "LoRaWAN": 6.5,
            "Sigfox": 5.0,
            "NB-IoT": 8.5,
            "LTE-M": 8.5,
            "6LoWPAN": 6.0,
        },
    }
)


SCENARIO_PRESETS = {
    "Agriculture intelligente": {
        "description": "Capteurs disperses, batterie longue duree, faible debit, couverture large.",
        "criteria": [
            "Consommation energie",
            "Portee",
            "Cout",
            "Scalabilite",
            "Fiabilite QoS",
            "Debit",
            "Latence",
        ],
        "weights": {
            "Consommation energie": 0.25,
            "Portee": 0.24,
            "Cout": 0.16,
            "Scalabilite": 0.14,
            "Fiabilite QoS": 0.10,
            "Debit": 0.05,
            "Latence": 0.06,
        },
        "constraints": {"Portee": 2.0, "Debit": 0.001, "Latence": 3000.0, "Consommation energie": 5.0},
    },
    "Maison intelligente": {
        "description": "Zone courte, cout bas, latence faible et installation simple.",
        "criteria": [
            "Cout",
            "Latence",
            "Consommation energie",
            "Debit",
            "Securite",
            "Fiabilite QoS",
            "Portee",
        ],
        "weights": {
            "Cout": 0.22,
            "Latence": 0.20,
            "Consommation energie": 0.18,
            "Debit": 0.14,
            "Securite": 0.11,
            "Fiabilite QoS": 0.10,
            "Portee": 0.05,
        },
        "constraints": {"Portee": 0.03, "Debit": 0.05, "Latence": 200.0, "Consommation energie": 8.0},
    },
    "Sante connectee": {
        "description": "Alertes sensibles, donnees personnelles, QoS et latence importantes.",
        "criteria": [
            "Fiabilite QoS",
            "Securite",
            "Latence",
            "Mobilite",
            "Consommation energie",
            "Debit",
            "Portee",
            "Cout",
        ],
        "weights": {
            "Fiabilite QoS": 0.24,
            "Securite": 0.22,
            "Latence": 0.18,
            "Mobilite": 0.12,
            "Consommation energie": 0.10,
            "Debit": 0.07,
            "Portee": 0.04,
            "Cout": 0.03,
        },
        "constraints": {"Portee": 0.05, "Debit": 0.05, "Latence": 2000.0, "Securite": 6.5, "Mobilite": 7.0},
    },
    "Ville intelligente": {
        "description": "Grande zone, milliers d'objets, cout et energie sous controle.",
        "criteria": [
            "Scalabilite",
            "Portee",
            "Consommation energie",
            "Cout",
            "Fiabilite QoS",
            "Securite",
            "Mobilite",
            "Latence",
        ],
        "weights": {
            "Scalabilite": 0.22,
            "Portee": 0.20,
            "Consommation energie": 0.16,
            "Cout": 0.14,
            "Fiabilite QoS": 0.11,
            "Securite": 0.08,
            "Mobilite": 0.05,
            "Latence": 0.04,
        },
        "constraints": {"Portee": 1.0, "Debit": 0.001, "Latence": 3000.0, "Consommation energie": 6.0},
    },
    "Industrie 4.0": {
        "description": "Controle local, latence et fiabilite prioritaires, securite elevee.",
        "criteria": [
            "Latence",
            "Fiabilite QoS",
            "Securite",
            "Debit",
            "Consommation energie",
            "Scalabilite",
            "Cout",
            "Portee",
        ],
        "weights": {
            "Latence": 0.24,
            "Fiabilite QoS": 0.22,
            "Securite": 0.17,
            "Debit": 0.12,
            "Consommation energie": 0.09,
            "Scalabilite": 0.07,
            "Cout": 0.05,
            "Portee": 0.04,
        },
        "constraints": {"Portee": 0.05, "Debit": 0.10, "Latence": 150.0, "Securite": 6.5},
    },
    "Suivi logistique": {
        "description": "Objets mobiles, couverture operateur, autonomie et fiabilite terrain.",
        "criteria": [
            "Mobilite",
            "Portee",
            "Consommation energie",
            "Fiabilite QoS",
            "Cout",
            "Securite",
            "Latence",
            "Debit",
        ],
        "weights": {
            "Mobilite": 0.30,
            "Fiabilite QoS": 0.18,
            "Portee": 0.14,
            "Consommation energie": 0.12,
            "Cout": 0.12,
            "Securite": 0.09,
            "Latence": 0.03,
            "Debit": 0.02,
        },
        "constraints": {"Portee": 1.0, "Debit": 0.001, "Latence": 3000.0, "Mobilite": 7.0},
    },
}


DOCUMENT_SYNTHESIS = [
    "Les surveys IoT distinguent les reseaux courte portee (Wi-Fi, BLE, ZigBee, 6LoWPAN) et longue portee/LPWAN ou cellulaires (LoRaWAN, Sigfox, NB-IoT, LTE-M).",
    "Les metriques recurrentes sont portee, debit, consommation energetique, latence, taille du reseau, cout, securite, mobilite et QoS.",
    "Le rapport PFA formalise le choix comme un probleme multicritere et retient AHP pour ponderer les criteres puis TOPSIS pour classer les alternatives.",
    "Les documents MCDM sur la sante, la durabilite et la ville intelligente justifient l'ajout de criteres de fiabilite, securite et contraintes de scenario.",
]


def weights_to_pairwise(criteria: list[str], weights: dict[str, float]) -> np.ndarray:
    values = np.array([weights.get(criterion, 1.0) for criterion in criteria], dtype=float)
    values = np.where(values <= 0, 1e-6, values)
    matrix = values[:, None] / values[None, :]
    return np.clip(matrix, 1 / 9, 9)


DEFAULT_PAIRWISE = weights_to_pairwise(
    list(SCENARIO_PRESETS["Ville intelligente"]["criteria"]),
    SCENARIO_PRESETS["Ville intelligente"]["weights"],
)


SAATY_OPTIONS = {
    "1 - importance egale": 1.0,
    "2 - intermediaire": 2.0,
    "3 - importance moderee": 3.0,
    "4 - intermediaire": 4.0,
    "5 - forte importance": 5.0,
    "6 - intermediaire": 6.0,
    "7 - tres forte importance": 7.0,
    "8 - intermediaire": 8.0,
    "9 - importance absolue": 9.0,
    "1/2 - inverse": 1 / 2,
    "1/3 - inverse moderee": 1 / 3,
    "1/4 - inverse": 1 / 4,
    "1/5 - inverse forte": 1 / 5,
    "1/6 - inverse": 1 / 6,
    "1/7 - inverse tres forte": 1 / 7,
    "1/8 - inverse": 1 / 8,
    "1/9 - inverse absolue": 1 / 9,
}
