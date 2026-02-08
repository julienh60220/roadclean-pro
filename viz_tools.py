import matplotlib.pyplot as plt
import streamlit as st

def dessiner_graphique_evolution(history_dict, color_hex='#4CAF50'):
    """Dessine le graphique sans titre en haut et avec fond transparent."""
    if not history_dict or len(history_dict) < 2:
        st.info("📊 Graphique disponible sous 2 jours d'activité.")
        return
    
    dates = sorted(history_dict.keys())
    values = [history_dict[d] for d in dates]
    
    # Création de la figure
    fig, ax = plt.subplots(figsize=(8, 3.5))
    
    # --- TRANSPARENCE & NETTOYAGE ---
    fig.patch.set_alpha(0.0) 
    ax.set_facecolor((0, 0, 0, 0)) 
    ax.set_title("") # Suppression du titre en haut
    
    # Courbe
    ax.plot(dates, values, marker='o', color=color_hex, linewidth=3, markersize=8)
    ax.fill_between(dates, values, color=color_hex, alpha=0.15)
    
    # Style des axes
    for spine in ax.spines.values():
        spine.set_visible(False)
    
    ax.tick_params(axis='x', colors='#2c3e50', labelsize=8)
    ax.tick_params(axis='y', colors='#2c3e50', labelsize=8)
    ax.grid(axis='y', linestyle='--', alpha=0.2)
    
    plt.xticks(rotation=45)
    
    st.pyplot(fig, clear_figure=True)