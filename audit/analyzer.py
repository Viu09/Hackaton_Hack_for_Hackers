#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Moteur d'analyse de sécurité IA-augmenté
Auteur: GitHub Copilot
"""

def analyze(system_data):
    findings = []
    score = 100

    ports = system_data["listening_ports"].lower()

    if "0.0.0.0" in ports:
        findings.append({
            "title": "Services exposés sur toutes les interfaces",
            "severity": "Élevé",
            "impact": "Surface d'attaque élargie",
            "based_on": "Ports bindés sur 0.0.0.0",
            "recommendations": [
                "Restreindre les bindings réseau",
                "Utiliser un firewall restrictif"
            ]
        })
        score -= 20

    if ":53" in ports:
        findings.append({
            "title": "Service DNS exposé",
            "severity": "Moyen",
            "impact": "Risque d'abus DNS ou d'amplification",
            "based_on": "Port 53 détecté",
            "recommendations": [
                "Restreindre l'accès au DNS",
                "Limiter aux IP nécessaires"
            ]
        })
        score -= 10

    if ":6443" in ports:
        findings.append({
            "title": "API Kubernetes détectée",
            "severity": "Élevé",
            "impact": "Accès à une interface critique",
            "based_on": "Port 6443 détecté",
            "recommendations": [
                "S'assurer que l'API n'est pas exposée",
                "Restreindre l'accès réseau"
            ]
        })
        score -= 15

    if "inactive" in system_data["firewall"].lower():
        findings.append({
            "title": "Firewall inactif",
            "severity": "Critique",
            "impact": "Absence totale de filtrage réseau",
            "based_on": "ufw / iptables",
            "recommendations": [
                "Activer le firewall",
                "Politique deny-all par défaut"
            ]
        })
        score -= 30

    return max(score, 0), findings