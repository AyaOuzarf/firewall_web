#!/bin/bash
# -------------------------------------------
# Script : list_rules.sh
# Objectif : Afficher toutes les règles iptables
# Utilisation : ./list_rules.sh
# -------------------------------------------

echo "📋 Liste des règles iptables (chaîne INPUT) :"
sudo iptables -L INPUT -v -n --line-numbers
