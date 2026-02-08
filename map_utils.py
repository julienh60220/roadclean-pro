# map_utils.py
import folium
from streamlit_folium import st_folium
from folium.plugins import LocateControl # Indispensable pour la géolocalisation

def creer_carte_radar(lat, lon, dechets_db):
    """
    Crée la carte avec un bouton de géolocalisation intégré.
    """
    m = folium.Map(
        location=[lat, lon], 
        zoom_start=13, 
        tiles="CartoDB positron"
    )

    # AJOUT DU BOUTON : Permet à l'utilisateur de cliquer pour se centrer
    LocateControl(
        auto_start=False,
        keepCurrentZoomLevel=True,
        flyTo=True
    ).add_to(m)

    # Marqueurs des déchets
    for d in dechets_db:
        folium.Marker(
            [d['lat'], d['lon']], 
            popup=f"<b>{d['type']}</b>",
            icon=folium.Icon(color="red", icon="trash", prefix='fa')
        ).add_to(m)
    
    return m

def rendu_carte(m):
    """Affiche la carte en pleine largeur."""
    return st_folium(
        m, 
        width=None, 
        height=550, 
        use_container_width=True
    )