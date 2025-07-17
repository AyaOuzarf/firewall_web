from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
import subprocess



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
