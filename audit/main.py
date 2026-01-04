#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI Security Audit - Pipeline d'audit de sécurité automatisé
Auteur: GitHub Copilot
Version: 3.0 - Version Finale Dense
"""

from collectors import collect
from analyzer import analyze
from report_generator import generate_report

TARGET = "127.0.0.1"

print("[*] Collecte des données...")
system_data = collect()

print("[*] Analyse sécurité...")
score, findings = analyze(system_data)

print("[*] Génération du rapport...")
report = generate_report(TARGET, system_data, score, findings)

with open("rapport_audit_complet.md", "w") as f:
    f.write(report)

print("✅ Rapport généré : rapport_audit_complet.md")