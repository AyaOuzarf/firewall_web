#!/bin/bash
# -------------------------------------------
# Script : save_rules.sh
# Objectif : Sauvegarder les règles iptables actuelles
# Utilisation : ./save_rules.sh
# -------------------------------------------

# Création du dossier si inexistant
sudo mkdir -p /etc/iptables

# Sauvegarde dans un fichier
sudo iptables-save > /etc/iptables/rules.v4

echo "💾 Règles sauvegardées dans /etc/iptables/rules.v4"
