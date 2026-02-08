import streamlit as st

def appliquer_style(p=None):
    if p is None:
        c_aura = "#0fd442" # Vert par défaut pour les éléments fonctionnels
        bg_style = "linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%)"
        box_bg = "#ffffff"
    else:
        c_aura = p.get('pref_couleur', "#0fd442")
        bg_style = p.get('color_bg', "#f5f7fa")
        box_bg = p.get('color_points_box', "#ffffff")

    st.markdown(f"""
        <style>
        .stApp {{ background: {bg_style} !important; background-attachment: fixed; }}
        
        /* --- TITRE CALQUÉ SUR POINTS-BOX --- */
        .main-title-container {{
            display: flex;
            justify-content: center;
            align-items: center;
            width: 100%;
            margin-bottom: 40px;
        }}

        .main-title {{
            background: linear-gradient(145deg, {box_bg}, #e6e6e6) !important; 
            border-left: 8px solid #2c3e50 !important; /* Bordure foncée style "relief" */
            border-radius: 15px !important;
            box-shadow: 8px 8px 16px rgba(0,0,0,0.1), 
                        -6px -6px 12px rgba(255,255,255,0.8) !important;
            padding: 20px 60px;
            text-align: center;
            font-size: 3.5rem;
            font-weight: 900;
            color: #2c3e50 !important;
            letter-spacing: 5px;
            margin: 0;
        }}

        /* --- CADRE AVATAR --- */
        .avatar-container {{
            display: flex;
            justify-content: center;
            align-items: center;
            margin-top: 15px;
            margin-bottom: 20px;
        }}
        
        .avatar-frame {{
            width: 175px;
            height: 175px;
            border: 6px solid {c_aura} !important;
            border-radius: 50% !important;
            background: {box_bg} !important;
            box-shadow: 8px 8px 16px rgba(0,0,0,0.2), 
                        -6px -6px 12px rgba(255,255,255,0.8) !important;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
        }}

        /* --- PSEUDO STYLE BADGE --- */
        .pseudo-container {{
            display: flex;
            justify-content: center;
            margin-bottom: 25px;
        }}

        .pseudo-badge {{
            background: linear-gradient(145deg, {box_bg}, #e6e6e6) !important;
            border-bottom: 4px solid {c_aura} !important;
            border-radius: 12px !important;
            padding: 8px 25px !important;
            font-size: 1.4rem !important;
            font-weight: 900 !important;
            color: {c_aura} !important;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            box-shadow: 5px 5px 10px rgba(0,0,0,0.15), 
                        -3px -3px 8px rgba(255,255,255,0.8) !important;
            width: fit-content;
        }}

        /* --- BLOCS EN RELIEF (POINTS, ETC.) --- */
        .points-box, .progression-box, .badge-card {{ 
            background: linear-gradient(145deg, {box_bg}, #e6e6e6) !important; 
            border-left: 5px solid {c_aura} !important; 
            border-radius: 15px !important;
            box-shadow: 6px 6px 12px rgba(0,0,0,0.15), 
                        -4px -4px 10px rgba(255,255,255,0.8) !important;
            color: #2c3e50 !important;
        }}

        .stProgress > div > div > div > div {{
            background-color: {c_aura} !important;
        }}

        .points-box, .progression-box {{ padding: 15px 20px; margin-bottom: 15px; }}
        
        .badge-card {{
            padding: 6px 15px;
            margin-bottom: 8px;
            display: table;
            font-weight: bold;
        }}

        .stButton>button {{
            background: linear-gradient(90deg, #0fd442, #0ca333) !important;
            color: white !important; border-radius: 12px !important;
            font-weight: bold !important; border: none !important;
        }}
        </style>
    """, unsafe_allow_html=True)