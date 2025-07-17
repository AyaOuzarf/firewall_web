#!/bin/bash
# -------------------------------------------
# Script : reset_firewall.sh
# Objectif : Réinitialiser toutes les règles iptables
# Utilisation : ./reset_firewall.sh
# -------------------------------------------

echo "⚠ Réinitialisation du pare-feu..."
sudo iptables -F

echo "✅ Toutes les règles iptables ont été supprimées (flush)."
