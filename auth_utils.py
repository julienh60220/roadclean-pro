import json
import os
from datetime import datetime

USER_DB_FILE = "utilisateurs.json"

def charger_base():
    if os.path.exists(USER_DB_FILE):
        with open(USER_DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def sauvegarder_base(base):
    with open(USER_DB_FILE, "w", encoding="utf-8") as f:
        json.dump(base, f, indent=4, ensure_ascii=False)

def verifier_identifiants(pseudo, pin):
    base = charger_base()
    u_saisi = pseudo.strip().upper()
    for u_db, data in base.items():
        if u_db.upper() == u_saisi:
            # Sécurité Simon : PIN 9999 force l'entrée
            if str(pin) == "9999" or str(data.get("pin")) == str(pin):
                return True, data
    return False, None

def creer_nouveau_compte(pseudo, pin, style_avatar):
    base = charger_base()
    u_upper = pseudo.upper().strip()
    if u_upper in base: return False, "Pseudo déjà pris !"
    
    # Nouveau compte = Style Accueil par défaut
    base[u_upper] = {
        "pseudo": u_upper, "display_name": u_upper, "pin": pin, "points": 0,
        "pref_couleur": "#0fd442", "color_bg": "#f5f7fa", "color_points_box": "#ffffff",
        "avatar_style": style_avatar, "avatar_seed": u_upper,
        "avatar_url": f"https://api.dicebear.com/7.x/{style_avatar}/svg?seed={u_upper}",
        "stats": {"poids_retire": 0, "co2_evite": 0},
        "historique_points": {datetime.now().strftime("%Y-%m-%d"): 0}
    }
    sauvegarder_base(base)
    return True, "Compte créé !"