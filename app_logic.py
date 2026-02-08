import streamlit as st
from datetime import datetime
from data_manager import sauvegarder_donnees, charger_base_utilisateurs
from user_service import ajouter_points
from map_utils import creer_carte_radar, rendu_carte

def afficher_classement(base_users):
    """Affiche le top 5 des utilisateurs."""
    st.write("---")
    st.subheader("🏆 Classement des Héros")
    
    # Tri des utilisateurs par points
    top_users = sorted(base_users.values(), key=lambda x: x.get('points', 0), reverse=True)
    
    for i, user in enumerate(top_users[:5]):
        medaille = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else "👤"
        pts = user.get('points', 0)
        nom = user.get('display_name', user['pseudo'])
        st.markdown(f"{medaille} **{nom}** : {pts} pts")

def afficher_radar(list_communes, base_users):
    """Gère l'affichage du Radar et les nouveaux signalements."""
    st.subheader("🚨 Radar des Signalements")
    
    st.info("💡 Cliquez sur la cible 🎯 sur la carte pour vous localiser précisément.")
    
    lat = st.session_state.get('current_lat', 48.8566)
    lon = st.session_state.get('current_lon', 2.3522)
    
    m = creer_carte_radar(lat, lon, st.session_state.dechets_db)
    out = rendu_carte(m)

    if out.get("last_clicked"):
        click_lat, click_lon = out["last_clicked"]["lat"], out["last_clicked"]["lng"]
        
        with st.form("signalement"):
            st.markdown(f"**📍 Nouveau signalement** ({click_lat:.4f}, {click_lon:.4f})")
            type_dechet = st.selectbox("Type de déchet", ["Plastique", "Verre", "Métal", "Mégots", "Encombrant"])
            
            if st.form_submit_button("VALIDER LE SIGNALEMENT"):
                p = st.session_state.user_profil
                
                nouveau = {
                    "lat": click_lat, 
                    "lon": click_lon, 
                    "type": type_dechet, 
                    "auteur": p['pseudo'],
                    "date": datetime.now().strftime("%Y-%m-%d")
                }
                
                # Ajout à la base locale des déchets
                st.session_state.dechets_db.append(nouveau)
                
                # Mise à jour des points ET sauvegarde via le service
                # Note: ajouter_points s'occupe maintenant de sauvegarder la base globale
                st.session_state.user_profil = ajouter_points(p, st.session_state.dechets_db)
                
                st.success("Signalement envoyé ! Points ajoutés au classement.")
                st.rerun()