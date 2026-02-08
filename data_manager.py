import json
import pandas as pd
import os

# Fichiers de stockage
USER_DB = "utilisateurs.json"
FILE_SAVE = "dechets_db.csv"
COMMUNES_FILE = "communes_france.csv"

def charger_base_utilisateurs():
    """Charge la totalité du dictionnaire des utilisateurs."""
    if os.path.exists(USER_DB):
        try:
            with open(USER_DB, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Erreur lors de la lecture de {USER_DB}: {e}")
            return {}
    return {}

def charger_communes():
    """Charge la base de données des communes françaises."""
    if os.path.exists(COMMUNES_FILE):
        try:
            return pd.read_csv(COMMUNES_FILE)
        except Exception as e:
            print(f"Erreur lors de la lecture de {COMMUNES_FILE}: {e}")
            return pd.DataFrame()
    return pd.DataFrame()

def sauvegarder_donnees(base_globale, dechets_list):
    """
    Sauvegarde la base complète des utilisateurs (JSON) et 
    la liste des signalements (CSV).
    """
    # 1. Sauvegarde des Utilisateurs
    # Correction : On sauvegarde le dictionnaire complet pour ne pas perdre d'utilisateurs
    try:
        with open(USER_DB, "w", encoding="utf-8") as f:
            json.dump(base_globale, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Erreur lors de la sauvegarde JSON: {e}")
    
    # 2. Sauvegarde des Signalements de déchets
    try:
        if dechets_list:
            df = pd.DataFrame(dechets_list)
            df.to_csv(FILE_SAVE, index=False, encoding="utf-8")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde CSV: {e}")

def mettre_a_jour_stats_commune(commune_nom, poids):
    """
    Optionnel : Permet de mettre à jour les stats d'une commune spécifique.
    Peut être étendu selon tes besoins futurs.
    """
    df_communes = charger_communes()
    if not df_communes.empty and commune_nom in df_communes['nom'].values:
        # Logique de mise à jour si tu as une colonne 'poids_total' par exemple
        pass

# Alias de compatibilité pour app.py
def charger_base():
    return charger_base_utilisateurs()