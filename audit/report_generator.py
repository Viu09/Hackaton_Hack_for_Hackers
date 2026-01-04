#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur de rapports professionnels d'audit de sécurité
Auteur: GitHub Copilot
"""

def generate_report(target, system_data, score, findings):
    report = f"""
# Rapport d'audit de sécurité – Analyse complète

---

## Résumé exécutif
Cible auditée : **{target}**

Score de sécurité global : **{score}/100**

Audit système & réseau non intrusif.

---

## 1. Cartographie du système

### OS & Kernel – Données collectées


{system_data['os']}
{system_data['kernel']}


### Analyse rapide
- Distribution Linux LTS adaptée à la production
- Version supportée, mais migration à anticiper
- Kernel à vérifier selon environnement (natif / virtualisé)

---

## 2. Cartographie réseau

### Interfaces réseau


{system_data['interfaces']}


### Analyse rapide
- Loopback présent (normal)
- Interface réseau active → exposition LAN
- IPv6 actif → filtrage à vérifier

---

### Routes réseau


{system_data['routes']}


### Analyse rapide
- Routes par défaut définies
- Flux sortants possibles vers l'extérieur

---

## 3. Exposition réseau – Ports et services en écoute

### Données collectées (ports, protocoles, processus)


{system_data['listening_ports']}


### Analyse rapide
- Services sur 127.0.0.1 : non exposés à distance
- Services sur IP réseau / 0.0.0.0 : accessibles depuis le LAN
- Ports sensibles détectés (DNS, API, services applicatifs)

---

## 4. Services actifs sur le système

### Données collectées


{system_data['services']}


### Analyse rapide
- Services système standards présents
- Identifier et désactiver les services non nécessaires
- Services réseau actifs = surface d'attaque indirecte

---

## 5. État du firewall

### Données collectées


{system_data['firewall']}


### Analyse rapide
- Vérifier la politique par défaut
- Autoriser uniquement les ports nécessaires

---

## 6. Constatations de sécurité
"""

    for f in findings:
        report += f"""
### {f['title']}
- Criticité : **{f['severity']}**
- Impact : {f['impact']}
- Basé sur : {f['based_on']}

Recommandations :
"""
        for r in f["recommendations"]:
            report += f"- {r}\n"

        report += "\n---\n"

    report += """
## 7. Recommandations globales
- Réduire l'exposition réseau au strict nécessaire
- Désactiver les services inutiles
- Maintenir l'OS et les services à jour
- Mettre en place journalisation et supervision
- Réaliser des audits réguliers

---

## 8. Limites
Audit non intrusif basé sur des observations système et réseau.
Aucune exploitation active réalisée.

⚠️ Usage strictement autorisé uniquement.
"""

    return report