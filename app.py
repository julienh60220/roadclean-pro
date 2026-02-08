import streamlit as st
import pandas as pd
import os
import random
from datetime import datetime

# Imports des configurations
from config import DICEBEAR_STYLES

# Imports des services (Nouvelle modularité)
from user_service import obtenir_badges, info_prochain_badge

# Imports des outils
from style_utils import appliquer_style
from data_manager import charger_base_utilisateurs, charger_communes, FILE_SAVE, sauvegarder_donnees
from viz_tools import dessiner_graphique_evolution
from auth_utils import verifier_identifiants, creer_nouveau_compte, charger_base
from app_logic import afficher_radar, afficher_classement

def initialiser_session():
    if 'auth' not in st.session_state: st.session_state.auth = False
    if 'user_profil' not in st.session_state: st.session_state.user_profil = None
    if 'dechets_db' not in st.session_state:
        try:
            st.session_state.dechets_db = pd.read_csv(FILE_SAVE).to_dict('records') if os.path.exists(FILE_SAVE) else []
        except: st.session_state.dechets_db = []
    
    params = st.query_params
    if "user" in params and not st.session_state.auth:
        u_url = params["user"].upper().strip()
        base = charger_base()
        if u_url in base:
            st.session_state.user_profil = base[u_url]
            st.session_state.auth = True

def main():
    st.set_page_config(page_title="RoadClean", page_icon="🌱", layout="wide")
    initialiser_session()

    if not st.session_state.auth:
        appliquer_style() 
        st.markdown('''
            <div class="main-title-container">
                <h1 class="main-title">ROAD CLEAN</h1>
            </div>
        ''', unsafe_allow_html=True)
        
        _, col_C, _ = st.columns([1, 1.8, 1])
        with col_C:
            t1, t2 = st.tabs(["🎮 CONNEXION", "✨ NOUVEAU HÉROS"])
            with t1:
                with st.form("login"):
                    u = st.text_input("NOM D'UTILISATEUR").upper().strip()
                    pin = st.text_input("CODE PIN", type="password")
                    if st.form_submit_button("LANCER LA PARTIE"):
                        success, profil = verifier_identifiants(u, pin)
                        if success:
                            st.session_state.auth, st.session_state.user_profil = True, profil
                            st.query_params["user"] = u 
                            st.rerun()
                        else: st.error("Identifiants incorrects.")
            with t2:
                with st.form("signup"):
                    nu = st.text_input("NOM DU HÉROS").upper().strip()
                    np = st.text_input("PIN (4 CHIFFRES)", type="password")
                    st_init = st.selectbox("UNIVERS VISUEL", list(DICEBEAR_STYLES.keys()))
                    if st.form_submit_button("CRÉER MON PERSO"):
                        if len(np) == 4 and nu:
                            ok, msg = creer_nouveau_compte(nu, np, DICEBEAR_STYLES[st_init])
                            if ok:
                                base = charger_base()
                                st.session_state.auth, st.session_state.user_profil = True, base[nu]
                                st.query_params["user"] = nu
                                st.balloons()
                                st.rerun()
    else:
        base_reelle = charger_base()
        pseudo = st.session_state.user_profil['pseudo']
        if pseudo in base_reelle:
            st.session_state.user_profil = base_reelle[pseudo]
        
        p = st.session_state.user_profil
        appliquer_style(p)
        pts = p.get('points', 0)
        theme_col = p.get('pref_couleur', "#0fd442")

        with st.sidebar:
            st.markdown(f'''
                <div class="avatar-container">
                    <div class="avatar-frame">
                        <img src="{p.get('avatar_url', '')}" style="width: 160px; height: 160px; object-fit: cover; border-radius: 50%;">
                    </div>
                </div>
            ''', unsafe_allow_html=True)
            
            st.markdown(f'''
                <div class="pseudo-container">
                    <div class="pseudo-badge">
                        {p.get("display_name", p["pseudo"])}
                    </div>
                </div>
            ''', unsafe_allow_html=True)
            
            st.divider()
            menu = st.radio("NAVIGATION", ["👤 MON PROFIL", "🚨 RADAR", "🏆 CLASSEMENT"])
            if st.button("🚪 QUITTER"):
                st.query_params.clear()
                st.session_state.auth = False
                st.rerun()

        if menu == "👤 MON PROFIL":
            tab_stats, tab_set = st.tabs(["📊 Statistiques", "🎨 Studio Design"])
            with tab_stats:
                c1, c2 = st.columns([1, 2])
                with c1:
                    st.markdown(f'''
                        <div class="points-box">
                            <p style="text-transform: uppercase; font-size: 0.7rem; font-weight: 800; opacity: 0.7; margin:0; letter-spacing: 1px;">Mes Points</p>
                            <h1 style="color:{theme_col}; font-size:2.4rem; margin:0; line-height:1; font-weight:900;">{pts}</h1>
                        </div>
                    ''', unsafe_allow_html=True)
                    
                    seuil, nom_badge = info_prochain_badge(pts)
                    prog = min(pts / seuil, 1.0)
                    
                    st.markdown(f'''
                        <div class="progression-box">
                            <p style="font-size: 0.85rem; font-weight: bold; margin-bottom: 10px; opacity:0.8;">🎯 OBJECTIF : {nom_badge.upper()}</p>
                    ''', unsafe_allow_html=True)
                    st.progress(prog)
                    st.markdown(f'<p style="font-size: 0.75rem; margin-top:5px; text-align:right;">{pts} / {seuil} pts</p></div>', unsafe_allow_html=True)

                    st.write("### 🏅 Mes Badges")
                    list_badges = obtenir_badges(pts)
                    if list_badges:
                        for b in list_badges:
                            st.markdown(f'<div class="badge-card">{b}</div>', unsafe_allow_html=True)
                    
                    st.divider()
                    st.metric("Poids collecté", f"{p.get('stats', {}).get('poids_retire', 0)} kg")
                
                with c2:
                    st.subheader("📈 Évolution")
                    dessiner_graphique_evolution(p.get('historique_points', {}), theme_col)

            with tab_set:
                st.subheader("🛠️ Studio Design")
                cs1, cs2 = st.columns(2)
                with cs1:
                    new_n = st.text_input("Surnom", p.get('display_name', p['pseudo']))
                    style_keys = list(DICEBEAR_STYLES.keys())
                    new_style_key = st.selectbox("Style d'univers", style_keys)
                    
                    col_seed, col_btn = st.columns([3, 1])
                    with col_btn:
                        st.write("##")
                        if st.button("🎲"):
                            st.session_state.rnd_seed = str(random.randint(1000, 9999))
                    with col_seed:
                        val_seed = st.session_state.get('rnd_seed', p.get('avatar_seed', p['pseudo']))
                        current_seed = st.text_input("Seed de l'avatar", val_seed)

                    ca1, ca2 = st.columns(2)
                    with ca1: new_aura = st.color_picker("Aura (Bordure)", p.get('pref_couleur', "#0fd442"))
                    with ca2: new_bg = st.color_picker("Fond App", p.get('color_bg', "#f5f7fa"))
                    
                with cs2:
                    slug = DICEBEAR_STYLES[new_style_key]
                    url_preview = f"https://api.dicebear.com/7.x/{slug}/svg?seed={current_seed}"
                    st.image(url_preview, width=200)
                    if st.button("💾 SAUVEGARDER"):
                        p.update({
                            'display_name': new_n, 'pref_couleur': new_aura, 
                            'color_bg': new_bg, 'avatar_seed': current_seed, 
                            'avatar_style': slug, 'avatar_url': url_preview
                        })
                        sauvegarder_donnees(p, st.session_state.dechets_db)
                        st.success("Design enregistré !")
                        st.rerun()

        elif menu == "🚨 RADAR":
            afficher_radar(charger_communes(), charger_base_utilisateurs())
            
        elif menu == "🏆 CLASSEMENT":
            afficher_classement(charger_base_utilisateurs())

if __name__ == "__main__":
    main()