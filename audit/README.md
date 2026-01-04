# 🔒 AI Security Audit Tool

Outil d'audit de sécurité automatisé avec analyse IA-augmentée pour systèmes Linux.

## 📋 Table des matières

- [Vue d'ensemble]
- [Fonctionnalités]
- [Architecture]
- [Installation]
- [Utilisation]
- [Structure du rapport]
- [Exemples]
- [Développement]
- [Contribuer]
- [Licence]

## 🎯 Vue d'ensemble

L'**AI Security Audit Tool** est un outil d'audit de sécurité automatisé conçu pour les professionnels de la cybersécurité. Il réalise des audits non-intrusifs de sécurité système et réseau, collecte des données techniques complètes et génère des rapports professionnels avec analyse IA-augmentée.

L'outil est particulièrement adapté pour :
- **Audits de sécurité pré-déploiement**
- **Évaluations de conformité**
- **Analyses de surface d'attaque**
- **Détections de vulnérabilités courantes**

## ✨ Fonctionnalités

### 🔍 Collecte de données complète
- **Informations système** : OS, kernel, architecture
- **Configuration réseau** : Interfaces, routes, connectivité
- **Services exposés** : Ports ouverts avec protocoles et processus
- **Services actifs** : Services système en cours d'exécution
- **État sécurité** : Configuration firewall et règles

### 🤖 Analyse IA-augmentée
- **Scoring automatique** : Évaluation sur 100 points
- **Détection intelligente** : Services exposés, DNS, API Kubernetes
- **Évaluation des risques** : Criticité Élevé/Moyen/Critique
- **Recommandations ciblées** : Actions correctives précises

### 📊 Rapport professionnel
- **Format Markdown structuré** : 8 sections complètes
- **Données brutes préservées** : Transparence totale
- **Analyses factuelles** : Courtes et ciblées
- **Aspect audit professionnel** : Crédible et complet

## 🏗️ Architecture

```
audit/
├── main.py                   # Orchestrateur principal
├── collectors.py             # Collecte des données système
├── analyzer.py               # Moteur d'analyse sécurité
├── report_generator.py       # Génération du rapport
├── rapport_audit_complet.md  # Rapport généré (sortie)
└── README.md                 # Cette documentation
```

### 📁 Description des composants

#### `main.py`
- **Rôle** : Point d'entrée et orchestration
- **Fonction** : Coordonne collecte → analyse → génération
- **Sortie** : Messages de progression + fichier rapport

#### `collectors.py`
- **Rôle** : Collecte des données système
- **Commandes utilisées** :
  - `cat /etc/os-release` : Informations OS
  - `uname -a` : Détails kernel
  - `ip addr` : Interfaces réseau
  - `ip route` : Tables de routage
  - `ss -tulnp` : Ports ouverts + processus
  - `systemctl list-units` : Services actifs
  - `ufw status` : État firewall

#### `analyzer.py`
- **Rôle** : Analyse de sécurité intelligente
- **Détections** :
  - Services exposés sur 0.0.0.0
  - Service DNS (port 53)
  - API Kubernetes (port 6443)
  - Firewall inactif
- **Scoring** : Pénalités basées sur criticité

#### `report_generator.py`
- **Rôle** : Génération du rapport Markdown
- **Structure** : 8 sections professionnelles
- **Contenu** : Données brutes + analyses ciblées

## 🚀 Installation

### Prérequis système

- **OS** : Linux (Ubuntu, Debian, CentOS, etc.)
- **Python** : Version 3.6 ou supérieure
- **Permissions** : Accès sudo pour certaines commandes
- **Outils système** : `ss`, `ip`, `systemctl`, `ufw`/`iptables`

### Installation automatique

```bash
# Cloner le repository
git clone https://github.com/Viu09/Hackaton_Hack_for_Hackers.git
cd Hackaton_Hack_for_Hackers/audit

# Rendre le script exécutable
chmod +x main.py

# Installation des dépendances système (si nécessaire)
sudo apt-get update
sudo apt-get install net-tools  # Pour certaines distributions
```

### Vérification de l'installation

```bash
# Test des commandes système
python3 -c "from collectors import collect; print('✅ Collecte OK' if collect() else '❌ Erreur')"

# Vérification des permissions
ss -tulnp >/dev/null && echo "✅ Commandes système OK" || echo "❌ Permissions insuffisantes"
```

## 📖 Utilisation

### Démarrage rapide

```bash
# Depuis le répertoire audit/
python3 main.py
```

### Processus d'exécution

1. **Collecte automatique** ⏳
   ```
   [*] Collecte des données...
   ```

2. **Analyse IA** 🤖
   ```
   [*] Analyse sécurité...
   ```

3. **Génération rapport** 📊
   ```
   [*] Génération du rapport...
   ✅ Rapport généré : rapport_audit_complet.md
   ```

### Fichiers générés

- **`rapport_audit_complet.md`** : Rapport complet au format Markdown
- **Console output** : Progression en temps réel

### Utilisation avancée

```bash
# Exécution silencieuse (pas de sortie console)
python3 main.py >/dev/null 2>&1

# Redirection du rapport
python3 main.py && mv rapport_audit_complet.md /path/to/reports/

# Intégration dans scripts
#!/bin/bash
cd /path/to/audit
python3 main.py
echo "Audit terminé - Rapport disponible"
```

## 📄 Structure du rapport

Le rapport généré suit une structure professionnelle en **8 sections** :

### 1. Résumé exécutif
- Cible auditée
- Score global sur 100
- Type d'audit (non-intrusif)

### 2. Cartographie du système
- **Données brutes** : OS, kernel, architecture
- **Analyse** : Évaluation de la distribution et version

### 3. Cartographie réseau
- **Interfaces** : Configuration réseau détaillée
- **Routes** : Tables de routage
- **Analyse** : Exposition réseau et IPv6

### 4. Exposition réseau
- **Données complètes** : `ss -tulnp` avec protocoles + processus
- **Analyse** : Services locaux vs réseau, ports sensibles

### 5. Services actifs
- **Liste complète** : Services système en cours
- **Analyse** : Identification des services critiques

### 6. État du firewall
- **Configuration** : Règles UFW/iptables
- **Analyse** : Politique par défaut et filtrage

### 7. Constatations de sécurité
- **Vulnérabilités détectées** : Avec criticité et impact
- **Recommandations** : Actions correctives spécifiques

### 8. Limites et recommandations
- **Périmètre d'audit** : Non-intrusif, observations uniquement
- **Recommandations globales** : Bonnes pratiques de sécurité

## 💡 Exemples

### Rapport typique généré

```markdown
# Rapport d'audit de sécurité – Analyse complète

## Résumé exécutif
Cible auditée : **127.0.0.1**
Score de sécurité global : **25/100**
Audit système & réseau non intrusif.

## 6. Constatations de sécurité

### Services exposés sur toutes les interfaces
- Criticité : **Élevé**
- Impact : Surface d'attaque élargie
- Basé sur : Ports bindés sur 0.0.0.0

### Service DNS exposé
- Criticité : **Moyen**
- Impact : Risque d'abus DNS ou d'amplification
- Basé sur : Port 53 détecté

### API Kubernetes détectée
- Criticité : **Élevé**
- Impact : Accès à une interface critique
- Basé sur : Port 6443 détecté
```

### Interprétation des scores

- **90-100** : Sécurité excellente
- **70-89** : Sécurité bonne avec améliorations mineures
- **50-69** : Vulnérabilités modérées à corriger
- **30-49** : Vulnérabilités importantes
- **0-29** : Sécurité critique à renforcer immédiatement

## 🔧 Développement

### Structure du code

```python
# Exemple d'extension analyzer.py
def analyze(system_data):
    findings = []
    score = 100

    # Ajouter nouvelle détection
    if "custom_condition" in system_data["custom_data"]:
        findings.append({
            "title": "Nouvelle vulnérabilité",
            "severity": "Moyen",
            "impact": "Impact spécifique",
            "based_on": "Source des données",
            "recommendations": ["Action 1", "Action 2"]
        })
        score -= 10

    return max(score, 0), findings
```

### Tests unitaires

```bash
# Test de la collecte
python3 -c "
from collectors import collect
data = collect()
print('Données collectées:', len(data), 'éléments')
print('Clés:', list(data.keys()))
"

# Test de l'analyse
python3 -c "
from analyzer import analyze
score, findings = analyze({'listening_ports': 'tcp 0.0.0.0:80'})
print('Score:', score, '- Findings:', len(findings))
"
```

### Debugging

```bash
# Mode verbose avec détails
python3 -c "
import subprocess
result = subprocess.run(['ss', '-tulnp'], capture_output=True, text=True)
print('Sortie ss:', repr(result.stdout))
print('Erreurs:', repr(result.stderr))
"
```

## 🤝 Contribuer

### Processus de contribution

1. **Fork** le repository
2. **Créer** une branche feature (`git checkout -b feature/nouvelle-fonction`)
3. **Commiter** les changements (`git commit -am 'Ajout nouvelle fonctionnalité'`)
4. **Push** la branche (`git push origin feature/nouvelle-fonction`)
5. **Créer** une Pull Request

### Types de contributions

- **Nouvelles détections** : Ajouter des analyses de sécurité
- **Améliorations UI** : Interface plus intuitive
- **Documentation** : Guides d'utilisation avancés
- **Tests** : Couverture de test étendue
- **Performance** : Optimisations de collecte

### Standards de code

- **PEP 8** : Respect des conventions Python
- **Docstrings** : Documentation des fonctions
- **Gestion d'erreurs** : Try/except appropriés
- **Logging** : Messages informatifs

## ⚠️ Licence et avertissements

### Licence
**Propriétaire** - Usage strictement autorisé uniquement.

### Avertissements importants

🚨 **USAGE RESPONSABLE UNIQUEMENT**
- Cet outil est destiné aux **audits de sécurité autorisés**
- **Respectez les lois et réglementations** en vigueur
- **N'utilisez pas** sur des systèmes sans permission explicite

⚠️ **LIMITATIONS TECHNIQUES**
- **Audit non-intrusif** : Aucune exploitation active
- **Observations uniquement** : Basé sur données système
- **Pas de garantie** : Détections automatiques, vérification manuelle recommandée

### Support et contact

- **Repository** : [GitHub](https://github.com/Viu09/Hackaton_Hack_for_Hackers)
- **Issues** : Pour signaler des bugs ou demandes de fonctionnalités
- **Documentation** : Ce README pour les détails d'utilisation

---

**🔒 Sécurisez vos systèmes avec intelligence artificielle**