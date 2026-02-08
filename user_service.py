# user_service.py
from datetime import datetime
from config import PALIERS_BADGES, POINTS_PAR_SIGNALEMENT
from data_manager import sauvegarder_donnees, charger_base_utilisateurs

def obtenir_badges(points):
    """Retourne la liste des noms de badges acquis selon les points."""
    return [nom for seuil, nom in PALIERS_BADGES if points >= seuil]

def info_prochain_badge(points):
    """Calcule le prochain palier à atteindre."""
    for seuil, nom in PALIERS_BADGES:
        if points < seuil:
            return seuil, nom
    return PALIERS_BADGES[-1]

def ajouter_points(profil, dechets_db, points=POINTS_PAR_SIGNALEMENT):
    """
    Met à jour les points, l'historique et synchronise avec la base globale.
    """
    # Mise à jour des points
    profil['points'] = profil.get('points', 0) + points
    
    # Mise à jour de l'historique
    today = datetime.now().strftime("%Y-%m-%d")
    if 'historique_points' not in profil:
        profil['historique_points'] = {}
    profil['historique_points'][today] = profil['points']
    
    # Mise à jour automatique des badges
    profil['badges'] = obtenir_badges(profil['points'])
    
    # Chargement de la base complète pour ne pas écraser les autres utilisateurs
    base_globale = charger_base_utilisateurs()
    base_globale[profil['pseudo']] = profil
    
    # Sauvegarde globale (on passe la base entière et la liste des déchets)
    sauvegarder_donnees(base_globale, dechets_db)
    
    return profil