#!/bin/bash
# -------------------------------------------
# Script : del_rule.sh
# Objectif : Supprimer une règle iptables par son numéro
# Utilisation : ./del_rule.sh <NUM>
# Exemple : ./del_rule.sh 3
# -------------------------------------------

if [ $# -ne 1 ]; then
    echo "Usage: $0 <NUMERO_DE_LA_REGLE>"
    exit 1
fi

NUM=$1

# Suppression de la règle dans la chaîne INPUT
sudo iptables -D INPUT $NUM

echo "🗑 Règle numéro $NUM supprimée."
