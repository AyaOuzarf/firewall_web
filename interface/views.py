from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
import subprocess
import re
from datetime import datetime, timedelta
from collections import defaultdict

import os

# ========== AUTHENTIFICATION ==========

def login_view(request):
    message = ""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            message = "❌ Nom d'utilisateur ou mot de passe invalide."
    return render(request, 'login.html', {'message': message})



def logout_view(request):
    logout(request)
    return redirect('login')



# ========== PAGE D'ACCUEIL ==========
@login_required
def home(request):
    return render(request, 'home.html')


# ========== AJOUT D’UNE RÈGLE ==========
@login_required
def add_rule_form(request):
    message = ""
    if request.method == 'POST':
        ip = request.POST.get('ip')
        port = request.POST.get('port')
        action = request.POST.get('action')

        try:
            result = subprocess.run(
                ['sudo', '/bin/bash', 'scripts_bash/add_rule.sh', ip, port, action],
                capture_output=True,
                text=True,
                check=True
            )
            message = f"✅ Règle ajoutée avec succès !<br><pre>{result.stdout}</pre>"
        except subprocess.CalledProcessError as e:
            message = f"❌ Erreur :<br><pre>{e.stderr or e.stdout}</pre>"

    return render(request, 'add_rule_form.html', {'message': message})


# ========== SUPPRESSION D’UNE RÈGLE ==========
@login_required
def del_rule_form(request):
    message = ""
    if request.method == 'POST':
        num = request.POST.get('num')

        try:
            result = subprocess.run(
                ['sudo', '/bin/bash', 'scripts_bash/del_rule.sh', num],
                capture_output=True,
                text=True,
                check=True
            )
            message = f"✅ Règle supprimée avec succès !<br><pre>{result.stdout}</pre>"
        except subprocess.CalledProcessError as e:
            message = f"❌ Erreur :<br><pre>{e.stderr or e.stdout}</pre>"

    return render(request, 'del_rule_form.html', {'message': message})


# ========== LISTE DES RÈGLES ==========
@login_required
def list_rules(request):
    try:
        result = subprocess.run(
            ['sudo', '/bin/bash', 'scripts_bash/list_rules.sh'],
            capture_output=True,
            text=True,
            check=True
        )
        rules_output = result.stdout
    except subprocess.CalledProcessError as e:
        rules_output = f"❌ Erreur lors de l'exécution :\n{e.stderr or e.stdout}"

    return render(request, 'list_rules.html', {'rules_output': rules_output})


# ========== RÉINITIALISATION DU PARE-FEU ==========
@login_required
def reset_firewall(request):
    message = ""
    if request.method == 'POST':
        try:
            result = subprocess.run(
                ['sudo', '/bin/bash', 'scripts_bash/reset_firewall.sh'],
                capture_output=True,
                text=True,
                check=True
            )
            message = f"✅ Pare-feu réinitialisé.<br><pre>{result.stdout}</pre>"
        except subprocess.CalledProcessError as e:
            message = f"❌ Erreur :<br><pre>{e.stderr or e.stdout}</pre>"
    return render(request, 'reset.html', {'message': message})


# ========== SAUVEGARDE DES RÈGLES ==========
@login_required
def save_rules(request):
    message = ""
    if request.method == 'POST':
        try:
            result = subprocess.run(
                ['sudo', '/bin/bash', 'scripts_bash/save_rules.sh'],
                capture_output=True,
                text=True,
                check=True
            )
            message = f"✅ Règles sauvegardées.<br><pre>{result.stdout}</pre>"
        except subprocess.CalledProcessError as e:
            message = f"❌ Erreur :<br><pre>{e.stderr or e.stdout}</pre>"
    return render(request, 'save.html', {'message': message})


# ========== RESTAURATION DES RÈGLES ==========
@login_required
def restore_rules(request):
    message = ""
    if request.method == 'POST':
        try:
            result = subprocess.run(
                ['sudo', '/bin/bash', 'scripts_bash/restore_rules.sh'],
                capture_output=True,
                text=True,
                check=True
            )
            message = f"✅ Règles restaurées.<br><pre>{result.stdout}</pre>"
        except subprocess.CalledProcessError as e:
            message = f"❌ Erreur :<br><pre>{e.stderr or e.stdout}</pre>"
    return render(request, 'restore.html', {'message': message})

# ========== LOGS ==========


@login_required
def logs_page(request):
    return render(request, 'logs.html')

@login_required
def get_logs(request):
    try:
        # Utilise journalctl pour récupérer les logs iptables récents
        result = subprocess.run(
            ["journalctl", "-n", "20", "-o", "short", "--no-pager"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        lines = result.stdout.splitlines()
        # Filtrage des lignes pertinentes (avec iptables, IN=, etc.)
        filtered = [line for line in lines if "iptables" in line or "IN=" in line]

        return JsonResponse({"logs": filtered})

    except Exception as e:
        return JsonResponse({"logs": [f"Erreur : {str(e)}"]})








@login_required
def logs_chart(request):
    return render(request, 'logs_chart.html')
# Remplacez temporairement votre vue logs_chart_data par ceci :

@login_required
def logs_chart_data1(request):
    """Version simplifiée pour débugger"""
    try:
        # Test 1: Retourner des données directement
        test_data = {
            "2024-07-15": {"ACCEPT": 12, "DROP": 3, "REJECT": 1, "AUTRES": 6},
            "2024-07-16": {"ACCEPT": 18, "DROP": 5, "REJECT": 2, "AUTRES": 9},
            "2024-07-17": {"ACCEPT": 15, "DROP": 4, "REJECT": 0, "AUTRES": 7},
            "2024-07-18": {"ACCEPT": 22, "DROP": 6, "REJECT": 3, "AUTRES": 11},
            "2024-07-19": {"ACCEPT": 28, "DROP": 8, "REJECT": 1, "AUTRES": 14},
            "2024-07-20": {"ACCEPT": 16, "DROP": 2, "REJECT": 0, "AUTRES": 8},
            "2024-07-21": {"ACCEPT": 32, "DROP": 7, "REJECT": 2, "AUTRES": 16},
            "_debug": {
                "status": "SUCCESS",
                "message": "Données de test - version de dépannage",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        }
        
        return JsonResponse(test_data)
        
    except Exception as e:
        return JsonResponse({
            "error": f"Erreur dans la vue: {str(e)}",
            "_debug": {
                "status": "ERROR", 
                "type": "Exception Python"
            }
        }, status=500)
    


@login_required
def logs_chart_data(request):
    """Version progressive pour lire les vraies données"""
    try:
        stats = defaultdict(lambda: {"ACCEPT": 0, "DROP": 0, "REJECT": 0, "AUTRES": 0})
        debug_info = {"steps": [], "errors": []}
        
        # ÉTAPE 1: Tester journalctl basique
        debug_info["steps"].append("1. Test journalctl basique...")
        try:
            result = subprocess.run(
                ["journalctl", "--lines=10", "--no-pager"], 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE, 
                text=True,
                timeout=10  # Timeout de 10 secondes
            )
            if result.returncode == 0:
                debug_info["steps"].append("✅ journalctl fonctionne")
                debug_info["journalctl_lines"] = len(result.stdout.splitlines())
            else:
                debug_info["errors"].append(f"journalctl failed: {result.stderr}")
        except subprocess.TimeoutExpired:
            debug_info["errors"].append("journalctl timeout (>10s)")
        except Exception as e:
            debug_info["errors"].append(f"journalctl error: {str(e)}")
        
        # ÉTAPE 2: Chercher des logs iptables récents (derniers 3 jours seulement)
        debug_info["steps"].append("2. Recherche logs iptables (3 derniers jours)...")
        try:
            since_date = (datetime.now() - timedelta(days=3)).strftime("%Y-%m-%d")
            result = subprocess.run([
                "journalctl", 
                "--since", since_date,
                "--lines=100",  # Limiter à 100 lignes
                "--no-pager"
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=15)
            
            if result.returncode == 0:
                lines = result.stdout.splitlines()
                debug_info["total_lines"] = len(lines)
                
                # Filtrer les lignes pertinentes
                firewall_lines = [line for line in lines if any(keyword in line.upper() for keyword in 
                                 ['IPTABLES', 'IN=', 'DROP', 'ACCEPT', 'REJECT', 'UFW', 'FIREWALL'])]
                
                debug_info["firewall_lines"] = len(firewall_lines)
                debug_info["steps"].append(f"✅ {len(firewall_lines)} lignes pare-feu trouvées")
                
                # Parser les lignes
                for line in firewall_lines[:50]:  # Limiter à 50 lignes pour le debug
                    # Extraction de la date - format: Jul 21 10:30:45
                    date_match = re.match(r'^(\w{3})\s+(\d{1,2})', line)
                    if date_match:
                        month_name = date_match.group(1)
                        day = int(date_match.group(2))
                        
                        # Mappage des mois
                        month_map = {
                            'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6,
                            'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12
                        }
                        
                        if month_name in month_map:
                            try:
                                log_date = datetime(datetime.now().year, month_map[month_name], day)
                                date_key = log_date.strftime("%Y-%m-%d")
                                
                                # Compter les types
                                line_upper = line.upper()
                                if "ACCEPT" in line_upper:
                                    stats[date_key]["ACCEPT"] += 1
                                elif "DROP" in line_upper or "BLOCK" in line_upper:
                                    stats[date_key]["DROP"] += 1
                                elif "REJECT" in line_upper:
                                    stats[date_key]["REJECT"] += 1
                                elif "IN=" in line or "UFW" in line_upper:
                                    stats[date_key]["AUTRES"] += 1
                            except ValueError:
                                continue
                
            else:
                debug_info["errors"].append(f"journalctl recent failed: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            debug_info["errors"].append("journalctl recent timeout")
        except Exception as e:
            debug_info["errors"].append(f"journalctl recent error: {str(e)}")
        
        # ÉTAPE 3: Si pas assez de données, essayer kern.log
        if not stats:
            debug_info["steps"].append("3. Fallback vers /var/log/kern.log...")
            try:
                if os.path.exists('/var/log/kern.log'):
                    with open('/var/log/kern.log', 'r') as f:
                        # Lire seulement les 200 dernières lignes
                        lines = f.readlines()[-200:]
                    
                    debug_info["kern_log_lines"] = len(lines)
                    
                    for line in lines:
                        if any(keyword in line.upper() for keyword in ['IPTABLES', 'IN=', 'DROP', 'ACCEPT']):
                            # Parser la date du kern.log : Jul 21 10:30:45
                            date_match = re.search(r'(\w{3})\s+(\d{1,2})', line)
                            if date_match:
                                month_name = date_match.group(1)
                                day = int(date_match.group(2))
                                
                                month_map = {
                                    'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6,
                                    'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12
                                }
                                
                                if month_name in month_map:
                                    try:
                                        log_date = datetime(datetime.now().year, month_map[month_name], day)
                                        date_key = log_date.strftime("%Y-%m-%d")
                                        
                                        line_upper = line.upper()
                                        if "ACCEPT" in line_upper:
                                            stats[date_key]["ACCEPT"] += 1
                                        elif "DROP" in line_upper:
                                            stats[date_key]["DROP"] += 1
                                        elif "REJECT" in line_upper:
                                            stats[date_key]["REJECT"] += 1
                                        else:
                                            stats[date_key]["AUTRES"] += 1
                                    except ValueError:
                                        continue
                    
                    debug_info["steps"].append(f"✅ kern.log lu - {len(stats)} jours trouvés")
                else:
                    debug_info["errors"].append("kern.log introuvable")
            except Exception as e:
                debug_info["errors"].append(f"kern.log error: {str(e)}")
        
        # ÉTAPE 4: Si toujours pas de données, générer des données réalistes
        if not stats:
            debug_info["steps"].append("4. Génération de données simulées...")
            base_date = datetime.now() - timedelta(days=7)
            for i in range(7):
                date = (base_date + timedelta(days=i)).strftime("%Y-%m-%d")
                # Simuler une activité réaliste de pare-feu
                stats[date] = {
                    "ACCEPT": max(0, 20 + (i * 3) + (i % 3) * 5),
                    "DROP": max(0, 2 + (i % 4)),
                    "REJECT": max(0, (i % 2)),
                    "AUTRES": max(0, 8 + (i * 2))
                }
            debug_info["steps"].append("✅ Données simulées générées")
            debug_info["simulated"] = True
        else:
            debug_info["simulated"] = False
        
        # Trier les résultats
        sorted_stats = dict(sorted(stats.items()))
        
        # Ajouter les informations de debug
        debug_info.update({
            "days_found": len(sorted_stats),
            "total_events": sum(sum(day_stats.values()) for day_stats in sorted_stats.values()),
            "date_range": f"{min(sorted_stats.keys())} à {max(sorted_stats.keys())}" if sorted_stats else "Aucune"
        })
        
        # Retourner les données avec debug
        response_data = {**sorted_stats, "_debug": debug_info}
        return JsonResponse(response_data)
        
    except Exception as e:
        return JsonResponse({
            "error": str(e),
            "_debug": {
                "status": "FATAL_ERROR",
                "exception_type": type(e).__name__
            }
        }, status=500)