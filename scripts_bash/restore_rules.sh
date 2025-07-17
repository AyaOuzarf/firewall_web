#!/bin/bash
# -------------------------------------------
# Script : restore_rules.sh
# Objectif : Restaurer les règles iptables depuis /etc/iptables/rules.v4
# Utilisation : ./restore_rules.sh
# -------------------------------------------

if [ -f /etc/iptables/rules.v4 ]; then
    sudo iptables-restore < /etc/iptables/rules.v4
    echo "🔄 Règles restaurées depuis /etc/iptables/rules.v4"
else
    echo "❌ Fichier /etc/iptables/rules.v4 introuvable. Faites d'abord une sauvegarde."
fi
