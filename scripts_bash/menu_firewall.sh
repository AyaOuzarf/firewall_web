#!/bin/bash

while true; do
    clear
    echo "🛡️  MENU FIREWALL"
    echo "1. Lister les règles"
    echo "2. Ajouter une règle"
    echo "3. Supprimer une règle"
    echo "4. Réinitialiser le pare-feu"
    echo "5. Sauvegarder les règles"
    echo "6. Restaurer les règles"
    echo "0. Quitter"
    read -p "👉 Choix : " choix

    case $choix in
        1)
            ./list_rules.sh
            read -p "Appuie sur Entrée..."
            ;;
        2)
            read -p "IP source : " ip
            read -p "Port destination : " port
            read -p "Action (DROP/ACCEPT) : " action
            ./add_rule.sh $ip $port $action
            read -p "Appuie sur Entrée..."
            ;;
        3)
            ./list_rules.sh
            read -p "Numéro de la règle à supprimer : " num
            ./del_rule.sh $num
            read -p "Appuie sur Entrée..."
            ;;
        4)
            ./reset_firewall.sh
            read -p "Appuie sur Entrée..."
            ;;
        5)
            ./save_rules.sh
            read -p "Appuie sur Entrée..."
            ;;
        6)
            ./restore_rules.sh
            read -p "Appuie sur Entrée..."
            ;;
        0)
            echo "👋 Bye Aya !"
            break
            ;;
        *)
            echo "❌ Choix invalide."
            read -p "Appuie sur Entrée..."
            ;;
    esac
done

