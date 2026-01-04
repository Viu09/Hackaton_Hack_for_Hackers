#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Collecteurs de données système et réseau pour l'audit de sécurité
Auteur: GitHub Copilot
"""

import subprocess

def cmd(c):
    try:
        return subprocess.check_output(
            c, shell=True, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except:
        return ""

def collect():
    return {
        "os": cmd("cat /etc/os-release"),
        "kernel": cmd("uname -a"),
        "interfaces": cmd("ip addr"),
        "routes": cmd("ip route"),
        "listening_ports": cmd("ss -tulnp"),
        "services": cmd("systemctl list-units --type=service --state=running --no-pager"),
        "firewall": cmd("ufw status verbose || iptables -L -n")
    }