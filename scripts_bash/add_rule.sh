#!/bin/bash
# -------------------------------------------
# Script : add_rule.sh
# Objectif : Ajouter une règle iptables
# Utilisation : ./add_rule.sh <IP> <PORT> <ACTION>
# Exemple : ./add_rule.sh 192.168.1.100 22 DROP
# -------------------------------------------

# Vérifie si 3 arguments sont passés
if [ $# -ne 3 ]; then
    echo "Usage: $0 <IP> <PORT> <ACTION>"
    echo "Exemple: $0 192.168.1.100 22 DROP"
    exit 1
fi

IP=$1
PORT=$2
ACTION=$3

# Ajout de la règle iptables
sudo iptables -A INPUT -s $IP -p tcp --dport $PORT -j $ACTION

echo "✅ Règle ajoutée : $ACTION le trafic TCP venant de $IP sur le port $PORT"
