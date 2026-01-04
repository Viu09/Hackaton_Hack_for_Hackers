
# Rapport d'audit de sécurité – Analyse complète

---

## Résumé exécutif
Cible auditée : **127.0.0.1**

Score de sécurité global : **55/100**

Audit système & réseau non intrusif.

---

## 1. Cartographie du système

### OS & Kernel – Données collectées


NAME="Ubuntu"
VERSION="20.04.6 LTS (Focal Fossa)"
ID=ubuntu
ID_LIKE=debian
PRETTY_NAME="Ubuntu 20.04.6 LTS"
VERSION_ID="20.04"
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
VERSION_CODENAME=focal
UBUNTU_CODENAME=focal
Linux Viu 6.6.87.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun  5 18:30:46 UTC 2025 x86_64 x86_64 x86_64 GNU/Linux


### Analyse rapide
- Distribution Linux LTS adaptée à la production
- Version supportée, mais migration à anticiper
- Kernel à vérifier selon environnement (natif / virtualisé)

---

## 2. Cartographie réseau

### Interfaces réseau


1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet 10.255.255.254/32 brd 10.255.255.254 scope global lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host 
       valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1420 qdisc mq state UP group default qlen 1000
    link/ether 00:15:5d:20:0b:da brd ff:ff:ff:ff:ff:ff
    inet 172.19.245.85/20 brd 172.19.255.255 scope global eth0
       valid_lft forever preferred_lft forever
    inet6 fe80::215:5dff:fe20:bda/64 scope link 
       valid_lft forever preferred_lft forever


### Analyse rapide
- Loopback présent (normal)
- Interface réseau active → exposition LAN
- IPv6 actif → filtrage à vérifier

---

### Routes réseau


default via 172.19.240.1 dev eth0 proto kernel 
172.19.240.0/20 dev eth0 proto kernel scope link src 172.19.245.85


### Analyse rapide
- Routes par défaut définies
- Flux sortants possibles vers l'extérieur

---

## 3. Exposition réseau – Ports et services en écoute

### Données collectées (ports, protocoles, processus)


Netid  State    Recv-Q   Send-Q      Local Address:Port      Peer Address:Port  Process                                                                         
udp    UNCONN   0        0          10.255.255.254:53             0.0.0.0:*                                                                                     
udp    UNCONN   0        0               127.0.0.1:323            0.0.0.0:*                                                                                     
udp    UNCONN   0        0                   [::1]:323               [::]:*                                                                                     
tcp    LISTEN   0        511             127.0.0.1:4232           0.0.0.0:*      users:(("node",pid=3900,fd=23))                                                
tcp    LISTEN   0        1000       10.255.255.254:53             0.0.0.0:*                                                                                     
tcp    LISTEN   0        511             127.0.0.1:46205          0.0.0.0:*      users:(("node",pid=1377,fd=21))                                                
tcp    LISTEN   0        4096            127.0.0.1:6443           0.0.0.0:*


### Analyse rapide
- Services sur 127.0.0.1 : non exposés à distance
- Services sur IP réseau / 0.0.0.0 : accessibles depuis le LAN
- Ports sensibles détectés (DNS, API, services applicatifs)

---

## 4. Services actifs sur le système

### Données collectées





### Analyse rapide
- Services système standards présents
- Identifier et désactiver les services non nécessaires
- Services réseau actifs = surface d'attaque indirecte

---

## 5. État du firewall

### Données collectées





### Analyse rapide
- Vérifier la politique par défaut
- Autoriser uniquement les ports nécessaires

---

## 6. Constatations de sécurité

### Services exposés sur toutes les interfaces
- Criticité : **Élevé**
- Impact : Surface d'attaque élargie
- Basé sur : Ports bindés sur 0.0.0.0

Recommandations :
- Restreindre les bindings réseau
- Utiliser un firewall restrictif

---

### Service DNS exposé
- Criticité : **Moyen**
- Impact : Risque d'abus DNS ou d'amplification
- Basé sur : Port 53 détecté

Recommandations :
- Restreindre l'accès au DNS
- Limiter aux IP nécessaires

---

### API Kubernetes détectée
- Criticité : **Élevé**
- Impact : Accès à une interface critique
- Basé sur : Port 6443 détecté

Recommandations :
- S'assurer que l'API n'est pas exposée
- Restreindre l'accès réseau

---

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
