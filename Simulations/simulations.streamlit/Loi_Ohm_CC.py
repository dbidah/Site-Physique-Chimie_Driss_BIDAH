import streamlit as st
import matplotlib.pyplot as plt
# ==================================
# Codes couleurs
# ==================================
couleurs = {0: "black",1: "brown",2: "red",3: "orange",4: "yellow",5: "green",6: "blue",7: "violet",8: "grey",9: "white"}
def code_couleur(R):
    R = int(R)
    if R < 10:
        d1 = 0
        d2 = R
        mult = 0
    elif R < 100:
        txt = str(R)
        d1 = int(txt[0])
        d2 = int(txt[1])
        mult = 0
    else:
        txt = str(R)
        d1 = int(txt[0])
        d2 = int(txt[1])
        mult = len(txt) - 2
    return (
        couleurs[d1],
        couleurs[d2],
        couleurs[mult],
        "gold")
# ==================================
# Dessin résistance
# ==================================
def dessiner_resistance(ax, x, y, valeur, nom):
    c1, c2, c3, c4 = code_couleur(valeur)
    ax.add_patch(
        plt.Rectangle((x, y - 0.25),2,0.5,facecolor="#F5DEB3",edgecolor="black",linewidth=2))
    bandes = [(c1, x + 0.3),(c2, x + 0.7),(c3, x + 1.1),(c4, x + 1.6)]
    for couleur, xpos in bandes:
        ax.add_patch(
            plt.Rectangle((xpos, y - 0.25),0.08,0.5,color=couleur))
    ax.text(x + 1,y + 0.35,f"{nom}={valeur:.0f} Ω",ha="center",fontsize=10,fontweight="bold")
# ==================================
# Générateur CC
# ==================================
def dessiner_generateur(ax, x, y, U):
    cercle = plt.Circle((x, y),0.7,fill=False,linewidth=2,color="blue")
    ax.add_patch(cercle)
    # Symbole G
    ax.text(x,y + 0.12,"G",fontsize=16,fontweight="bold",ha="center")
    # Tension
    ax.text(x,y - 0.30,f"{U:.1f} V",fontsize=9,color="blue",ha="center")
    # Bornes
    ax.text(x - 0.45,y,"+",fontsize=16,fontweight="bold",color="blue",ha="center",va="center")
    ax.text(x + 0.45,y,"-",fontsize=16,fontweight="bold",color="blue",ha="center",va="center")
# ==================================
# Ampèremètre
# ==================================
def dessiner_amperemetre(ax, x, y, I=None):

    fond = plt.Circle(
        (x, y),
        0.52,
        color="white",
        zorder=20
    )

    ax.add_patch(fond)

    cercle = plt.Circle(
        (x, y),
        0.50,
        facecolor="white",
        edgecolor="red",
        linewidth=2,
        zorder=21
    )

    ax.add_patch(cercle)

    ax.text(
        x,
        y + 0.05,
        "A",
        fontsize=12,
        fontweight="bold",
        ha="center",
        zorder=22
    )

    if I is not None:
        ax.text(
            x,
            y - 0.22,
            f"{I:.4f}",
            fontsize=8,
            color="red",
            ha="center",
            zorder=22
        )
# ==================================
# Voltmètre
# ==================================
def dessiner_voltmetre(ax, x, y, U=None):

    cercle = plt.Circle(
        (x, y),
        0.45,
        fill=False,
        linewidth=2,
        color="green"
    )

    ax.add_patch(cercle)

    ax.text(
        x,
        y + 0.05,
        "V",
        fontsize=12,
        fontweight="bold",
        ha="center"
    )

    if U is not None:
        ax.text(
            x,
            y - 0.22,
            f"{U:.1f}",
            fontsize=8,
            color="green",
            ha="center"
        )
# ==================================
# Voltmètre branché aux bornes
# ==================================
def dessiner_voltmetre_resistance(ax, x_res, y_res, U):
    x_gauche = x_res
    x_droite = x_res + 2
    x_centre = x_res + 1
    y_volt = y_res - 0.9
    # Fils du voltmètre
    ax.plot([x_gauche, x_gauche],[y_res, y_volt],color="green",linewidth=1.5)
    ax.plot([x_droite, x_droite],[y_res, y_volt],color="green",linewidth=1.5)
    ax.plot([x_gauche, x_centre - 0.45],[y_volt, y_volt],color="green",linewidth=1.5)
    ax.plot([x_centre + 0.45, x_droite],[y_volt, y_volt],color="green",linewidth=1.5)
    # Voltmètre
    dessiner_voltmetre(ax,x_centre,y_volt,U)
# ==================================
# Flèche du courant
# ==================================
def dessiner_fleche_courant(ax, x1, y1, x2, y2):
    ax.arrow(x1,y1,x2 - x1,y2 - y1,length_includes_head=True,head_width=0.12,head_length=0.18,fc="red",ec="red",linewidth=2.5)
# ==================================
# Flèche de tension
# ==================================
def dessiner_fleche_tension(ax, x1, x2, y, nom):
    # ligne de tension
    ax.annotate("",xy=(x2, y),xytext=(x1, y),arrowprops=dict(arrowstyle="<-",color="blue",lw=2))
    # nom de la tension
    ax.text((x1 + x2) / 2,y + 0.15,nom,color="blue",fontsize=11,fontweight="bold",ha="center")
# ==================================
# Nom du courant
# ==================================
def dessiner_nom_courant(ax, x, y, nom):
    ax.text(x,y,nom,color="red",fontsize=11,fontweight="bold",ha="center")

# ==================================
# Schéma série
# ==================================
def schema_serie(R1, R2, R3,U,U1, U2, U3,It,afficher_mesures=False):
    fig, ax = plt.subplots(figsize=(11, 4))
    ax.plot([0, 1], [0, 0], "k", linewidth=2)
    ax.plot([3, 4], [0, 0], "k", linewidth=2)
    ax.plot([6, 7], [0, 0], "k", linewidth=2)
    ax.plot([9, 10], [0, 0], "k", linewidth=2)
    dessiner_resistance(ax, 1, 0, R1, "R1")
    dessiner_resistance(ax, 4, 0, R2, "R2")
    dessiner_resistance(ax, 7, 0, R3, "R3")
    ax.plot([0, 0], [0, -2.2], "b")
    ax.plot([10, 10], [0, -2.2], "b")
    ax.plot([0, 4.3], [-2.2, -2.2], "b")
    ax.plot([5.7, 10], [-2.2, -2.2], "b")
    dessiner_generateur(ax, 5, -2.2, U)
    if afficher_mesures:
        dessiner_voltmetre_resistance(ax,1,0,U1 if st.session_state.afficher_tensions else None)
        dessiner_voltmetre_resistance(ax,4,0,U2 if st.session_state.afficher_tensions else None)
        dessiner_voltmetre_resistance(ax,7,0,U3 if st.session_state.afficher_tensions else None)
        # Tension U1
        dessiner_fleche_tension(ax,1,3,1.2,"U1")
        # Tension U2
        dessiner_fleche_tension(ax,4,6,1.2,"U2")
        # Tension U3
        dessiner_fleche_tension(ax,7,9,1.2,"U3")
        # Tension U    
        dessiner_fleche_tension(ax,4.2,5.8,-3.4,"U")
        dessiner_amperemetre(ax,2.5,-2.2,It if st.session_state.afficher_intensites else None)
        # avant R1
        dessiner_fleche_courant(ax, 0.3, 0, 0.8, 0)
        dessiner_nom_courant(ax, 0.55, 0.35, "I1")
        # entre R1 et R2
        dessiner_fleche_courant(ax, 3.2, 0, 3.7, 0)
        dessiner_nom_courant(ax, 3.45, 0.35, "I2")
        # entre R2 et R3
        dessiner_fleche_courant(ax, 6.2, 0, 6.7, 0)
        dessiner_nom_courant(ax, 6.45, 0.35, "I3")
        # à gauche du générateur
        dessiner_fleche_courant(ax,4.0, -2.2,3.5, -2.2)
        dessiner_nom_courant(ax, 3.5, -1.9, "I")
    ax.set_xlim(-1, 11)
    ax.set_ylim(-3.5, 2)
    ax.axis("off")
    return fig
# ==================================
# Schéma parallèle
# ==================================
def schema_parallele(R1, R2, R3,U,U1, U2, U3,I1,I2,I3,It,afficher_mesures=False):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot([0, 0], [-1, 6.5], "k", linewidth=2)
    ax.plot([8, 8], [-1, 6.5], "k", linewidth=2)
    # R1
    ax.plot([0, 3], [6.5, 6.5], "k", linewidth=2)
    ax.plot([5, 8], [6.5, 6.5], "k", linewidth=2)
    dessiner_resistance(ax,3,6.5,R1,"R1")
    # R2
    ax.plot([0, 3], [4, 4], "k", linewidth=2)
    ax.plot([5, 8], [4, 4], "k", linewidth=2)
    dessiner_resistance(ax,3,4,R2,"R2")
    # R3
    ax.plot([0, 3], [1.5, 1.5], "k", linewidth=2)
    ax.plot([5, 8], [1.5, 1.5], "k", linewidth=2)
    dessiner_resistance(ax,3,1.5,R3,"R3")
    ax.plot([0, 3.3], [-1, -1], "b")
    ax.plot([4.7, 8], [-1, -1], "b")
    dessiner_generateur(ax, 4, -1, U)
    if afficher_mesures:
        dessiner_amperemetre(ax, 1.4, 6.5, I1 if st.session_state.afficher_intensites else None)
        dessiner_amperemetre(ax, 1.4, 4, I2 if st.session_state.afficher_intensites else None)
        dessiner_amperemetre(ax, 1.4, 1.5, I3 if st.session_state.afficher_intensites else None)
        # avant R3
        dessiner_fleche_courant(ax, 0.3, 1.5, 0.8, 1.5)
        dessiner_nom_courant(ax, 0.8, 1, "I3")
        # avant R2
        dessiner_fleche_courant(ax, 0.3, 4, 0.8, 4)
        dessiner_nom_courant(ax, 0.8, 3.5, "I2")
        # avant R1
        dessiner_fleche_courant(ax, 0.3, 6.5, 0.8, 6.5)
        dessiner_nom_courant(ax, 0.8, 6.1, "I1")
        dessiner_voltmetre_resistance(ax, 3, 6.5,U1 if st.session_state.afficher_tensions else None)
        dessiner_voltmetre_resistance(ax, 3, 4, U2 if st.session_state.afficher_tensions else None)
        dessiner_voltmetre_resistance(ax, 3, 1.5, U3 if st.session_state.afficher_tensions else None)
        dessiner_amperemetre(ax, 1.4, -1, It if st.session_state.afficher_intensites else None)
        # après le générateur
        dessiner_fleche_courant(ax, 2.5, -1, 2, -1)
        dessiner_nom_courant(ax, 2, -1.5, "I")
        # Tension U1
        dessiner_fleche_tension(ax,3,5,7.2,"U1")
        # Tension U2
        dessiner_fleche_tension(ax,3,5,4.7,"U2")
        # Tension U3
        dessiner_fleche_tension(ax,3,5,2.2,"U3")
        dessiner_fleche_tension(ax,3,5,-2.2,"U")
    ax.set_xlim(-1, 9)
    ax.set_ylim(-2.5, 7.5)
    ax.axis("off")
    return fig
# ==================================
# Montages mixtes
# ==================================
def schema_mixte1(R1, R2, R3,U, U1, U2, U3,I1, I2, I3, It,afficher_mesures=False):
    fig, ax = plt.subplots(figsize=(12, 6))
    # Branche supérieure
    ax.plot([-1, 1], [4, 4], "k", lw=2)
    dessiner_resistance(ax, 1, 4, R1, "R1")
    ax.plot([3, 5], [4, 4], "k", lw=2)
    dessiner_resistance(ax, 5, 4, R2, "R2")
    ax.plot([7, 8], [4, 4], "k", lw=2)
    # Branche inférieure
    ax.plot([-1, 3], [1.5, 1.5], "k", lw=2)
    dessiner_resistance(ax, 3, 1.5, R3, "R3")
    ax.plot([5, 8], [1.5, 1.5], "k", lw=2)
    # Montants gauche et droite
    ax.plot([-1, -1], [1, 4], "k", lw=2)
    ax.plot([8, 8], [1, 4], "k", lw=2)
    # Générateur
    dessiner_generateur(ax, 4, -1, U)
    ax.plot([-1, -1], [1, -1], "b", lw=2)
    ax.plot([8, 8], [1, -1], "b", lw=2)
    ax.plot([-1, 3.3], [-1, -1], "b", lw=2)
    ax.plot([4.7, 8], [-1, -1], "b", lw=2)
    if afficher_mesures:
        dessiner_voltmetre_resistance(ax, 1, 4, U1 if st.session_state.afficher_tensions else None)
        dessiner_fleche_tension(ax,1,3,5,"U1")
        dessiner_voltmetre_resistance(ax, 5, 4, U2 if st.session_state.afficher_tensions else None)
        dessiner_fleche_tension(ax,5,7,5,"U2")
        dessiner_voltmetre_resistance(ax, 3, 1.5, U3 if st.session_state.afficher_tensions else None)
        dessiner_fleche_tension(ax,3,5,2.4,"U3")
        dessiner_amperemetre(ax, 0.2, 4, I1 if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, -1, 4, -0.5, 4)
        dessiner_nom_courant(ax, -0.5, 4.5, "I1")
        dessiner_amperemetre(ax, 4.2, 4, I2 if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 3, 4, 3.5, 4)
        dessiner_nom_courant(ax, 3.5, 4.5, "I2")
        dessiner_amperemetre(ax, 1.2, 1.5, I3 if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 0, 1.5, 0.5, 1.5)
        dessiner_nom_courant(ax, 0.5, 2, "I3")
        dessiner_amperemetre(ax, 1.2, -1, It if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 0.5, -1, 0, -1)
        dessiner_nom_courant(ax, 0, -0.5, "I")    
        dessiner_fleche_tension(ax,3,5,-2.2,"U")
    ax.set_xlim(-1, 9)
    ax.set_ylim(-2.5, 6)
    ax.axis("off")
    return fig
def schema_mixte2(R1, R2, R3,U, U1, U2, U3,I1, I2, I3, It,afficher_mesures=False):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot([0, 0.5], [2, 2], "k", lw=2)     # fil avant noeud à gauche
    ax.plot([0.5, 2.5], [3, 3], "k", lw=2)     # fil à gauche de R1
    ax.plot([4.5, 5], [3, 3], "k", lw=2)     # fil à droite de R1
    ax.plot([0.5, 2.5], [0.5, 0.5], "k", lw=2) # fil à gauche de R2
    ax.plot([4.5, 5], [0.5, 0.5], "k", lw=2) # fil à droite de R2
    ax.plot([5, 6], [2, 2], "k", lw=2)     # fil à gauche de R3
    ax.plot([8, 10], [2, 2], "k", lw=2)    # fil à droite de R3
    ax.plot([0.5, 0.5], [0.5, 3], "k", lw=2)   # fil vertical à gauche
    ax.plot([5, 5], [0.5, 3], "k", lw=2)   # fil vertical à droite
    # connexions générateur
    ax.plot([0, 0], [2, -1], "b", lw=2)
    ax.plot([10, 10], [2, -1], "b", lw=2)
    ax.plot([0, 4.3], [-1, -1], "b", lw=2)
    ax.plot([5.7, 10], [-1, -1], "b", lw=2)
    # Bornes générateur
    dessiner_generateur(ax, 5, -1, U)
    
    ax.plot(0, 2, "ko", ms=8)
    ax.plot(10, 2, "ko", ms=8)
    # Connexions résistances
    dessiner_resistance(ax, 2.5, 3, R1, "R1")
    dessiner_resistance(ax, 2.5, 0.5, R2, "R2")
    dessiner_resistance(ax, 6, 2, R3, "R3")
    if afficher_mesures:
        dessiner_voltmetre_resistance(ax, 2.5, 3, U1 if st.session_state.afficher_tensions else None)
        dessiner_fleche_tension(ax,2.5,4.5,3.8,"U1")
        dessiner_voltmetre_resistance(ax, 2.5, 0.5, U2 if st.session_state.afficher_tensions else None)
        dessiner_fleche_tension(ax,2.5,4.5,1.2,"U2")
        dessiner_voltmetre_resistance(ax, 6, 2, U3 if st.session_state.afficher_tensions else None)
        dessiner_fleche_tension(ax,6,8,2.8,"U3")
        dessiner_fleche_tension(ax,4,6,-2.2,"U")
        dessiner_amperemetre(ax, 1.8, 3, I1 if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 0.5, 3, 1, 3)
        dessiner_nom_courant(ax, 1, 3.5, "I1")
        dessiner_amperemetre(ax, 1.8, 0.5, I2 if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 0.5, 0.5, 1, 0.5)
        dessiner_amperemetre(ax, 9, 2, I3 if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 8, 2, 8.5, 2)
        dessiner_nom_courant(ax, 8.5, 2.5, "I3")
        dessiner_amperemetre(ax, 1.2, -1, It if st.session_state.afficher_intensites else None)
        dessiner_fleche_courant(ax, 2.2, -1, 1.7, -1)
        dessiner_nom_courant(ax, 1.7, -0.5, "I") 
    #Limites fenêtre
    ax.set_xlim(-1, 11)
    ax.set_ylim(-2.5, 5)
    ax.axis("off")
    return fig
# ==================================
# Interface Streamlit
# ==================================
def afficher():
    st.title("⚡ Loi d'Ohm en CC")

    if "validation_valeurs_tensions" not in st.session_state:
        st.session_state.validation_valeurs_tensions = False
    
    if "score" not in st.session_state:
        st.session_state.score = 0

    if "validation_tensions" not in st.session_state:
        st.session_state.validation_tensions = False

    if "validation_intensites" not in st.session_state:
        st.session_state.validation_intensites = False

    if "afficher_tensions" not in st.session_state:
        st.session_state.afficher_tensions = False

    if "afficher_intensites" not in st.session_state:
        st.session_state.afficher_intensites = False
    
    # -----------------------------
    # Variables de session
    # -----------------------------
    if "montage" not in st.session_state:
        st.session_state.montage = None
    # ============================
    # Saisie des résistances
    # ============================
    st.subheader("Valeurs des résistances")
    col1, col2, col3 = st.columns(3)
    with col1:
        R1 = st.number_input("R1 (Ω)",min_value=1.0,value=100.0)
    with col2:
        R2 = st.number_input("R2 (Ω)",min_value=1.0,value=220.0)
    with col3:
        R3 = st.number_input("R3 (Ω)",min_value=1.0,value=330.0)
    # ============================
    # Générateur CC
    # ============================
    st.subheader("Générateur de tension")
    U = st.slider(
    "Tension U (V)",
    min_value=1.0,
    max_value=30.0,
    value=12.0,
    step=0.5)
    # ============================
    # Choix du montage
    # ============================
    st.subheader("Dessiner un montage")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("Série"):
            st.session_state.validation_valeurs_tensions = False
            st.session_state.montage = "Série"
            st.session_state.score = 0
            st.session_state.validation_tensions = False
            st.session_state.validation_intensites = False
            st.session_state.afficher_tensions = False
            st.session_state.afficher_intensites = False
    with c2:
        if st.button("Parallèle"):
            st.session_state.validation_valeurs_tensions = False
            st.session_state.montage = "Parallèle"
            st.session_state.score = 0
            st.session_state.validation_tensions = False
            st.session_state.validation_intensites = False
            st.session_state.afficher_tensions = False
            st.session_state.afficher_intensites = False
    with c3:
        if st.button("(R1+R2)//R3"):
            st.session_state.validation_valeurs_tensions = False
            st.session_state.montage = "(R1 + R2) // R3"
            st.session_state.score = 0
            st.session_state.validation_tensions = False
            st.session_state.validation_intensites = False
            st.session_state.afficher_tensions = False
            st.session_state.afficher_intensites = False
    with c4:
        if st.button("(R1//R2)+R3"):
            st.session_state.validation_valeurs_tensions = False
            st.session_state.montage = "(R1 // R2) + R3"
            st.session_state.score = 0
            st.session_state.validation_tensions = False
            st.session_state.validation_intensites = False
            st.session_state.afficher_tensions = False
            st.session_state.afficher_intensites = False
    montage = st.session_state.montage

     # -----------------------------
    # Calculs
    # -----------------------------
    if montage is None:
        st.info("👆 Cliquer sur un montage pour vérifier")
        return
    if montage == "Série":
        Req = R1 + R2 + R3
        It = U / Req
        I1 = I2 = I3 = It
        U1 = I1 * R1
        U2 = I2 * R2
        U3 = I3 * R3
        fig = schema_serie(R1, R2, R3,U, U1, U2, U3, It,afficher_mesures=st.session_state.validation_valeurs_tensions)
    elif montage == "Parallèle":
        Req = 1 / (1/R1 + 1/R2 + 1/R3)
        I1 = U / R1
        I2 = U / R2
        I3 = U / R3
        It = I1 + I2 + I3
        U1 = U2 = U3 = U
        fig = schema_parallele(R1, R2, R3,U, U1, U2, U3,I1,I2,I3,It,afficher_mesures=st.session_state.validation_valeurs_tensions)
    elif montage == "(R1 + R2) // R3":
        R12 = R1 + R2
        Req = 1 / (1/R12 + 1/R3)
        It = U / Req
        I12 = U / R12
        I1 = I2 = I12
        I3 = U / R3
        U1 = I1 * R1
        U2 = I2 * R2
        U3 = U
        fig = schema_mixte1(R1, R2, R3,U, U1, U2, U3,I1,I2,I3,It,afficher_mesures=st.session_state.validation_valeurs_tensions)
    elif montage == "(R1 // R2) + R3":
        R12 = (R1 * R2) / (R1 + R2)
        Req = R12 + R3
        It = U / Req
        U3 = It * R3
        U12 = U - U3
        I1 = U12 / R1
        I2 = U12 / R2
        I3 = It
        U1 = U12
        U2 = U12
        fig = schema_mixte2(R1, R2, R3,U, U1, U2, U3,I1,I2,I3,It,afficher_mesures=st.session_state.validation_valeurs_tensions)
    st.pyplot(fig)

    st.subheader("❓ Formules des tensions")

    st.info("""Cochez la ou les bonnes réponses.Plusieurs réponses peuvent être correctes.""")

    if montage == "Série":
        reponses_tension = st.multiselect("U1 peut être calculée par :",[
        "U1 = I*R1","U1 = U-U2-U3","U1 = U*R1/(R1+R2+R3)","U1 = U"])
        bonnes_reponses_tension = {"U1 = I*R1","U1 = U-U2-U3","U1 = U*R1/(R1+R2+R3)"}

    if not st.session_state.validation_tensions:

        if st.button("Valider les tensions", key="valider_tensions"):

            if set(reponses_tension) == bonnes_reponses_tension:

                st.session_state.score += 50
                st.session_state.validation_tensions = True
                st.rerun()

            else:

                st.error("❌ Réponse incorrecte")

    else:

        st.success("✅ Bonne réponse")

        st.subheader("📝 Calcul des tensions")

        u1_eleve = st.number_input(
        "Valeur de U1 (V)",
        min_value=0.0,
        step=0.1,
        key="u1_eleve"
    )

        u2_eleve = st.number_input(
        "Valeur de U2 (V)",
        min_value=0.0,
        step=0.1,
        key="u2_eleve"
    )

        u3_eleve = st.number_input(
        "Valeur de U3 (V)",
        min_value=0.0,
        step=0.1,
        key="u3_eleve"
    )

        if not st.session_state.validation_valeurs_tensions:

            if st.button(
            "Valider les valeurs des tensions",
            key="valider_valeurs_tensions"
        ):

                tol = 0.1

                correct_u1 = abs(u1_eleve - U1) < tol
                correct_u2 = abs(u2_eleve - U2) < tol
                correct_u3 = abs(u3_eleve - U3) < tol

                if correct_u1 and correct_u2 and correct_u3:

                    st.session_state.validation_valeurs_tensions = True
                    st.session_state.afficher_tensions = True

                    st.success("✅ Bonne réponse")

                else:

                    st.error("❌ Mauvaise réponse")

                    st.write(
                    f"Valeurs attendues : "
                    f"U1 = {U1:.1f} V, "
                    f"U2 = {U2:.1f} V, "
                    f"U3 = {U3:.1f} V"
                )

                st.rerun()

        else:

            st.success("✅ Bonne réponse")

            st.info(
            f"U1 = {U1:.1f} V | "
            f"U2 = {U2:.1f} V | "
            f"U3 = {U3:.1f} V"
        )

        if st.session_state.afficher_tensions:

            st.subheader("❓ Formules des intensités")

        st.info("""
        Cochez la ou les bonnes réponses.
        Plusieurs réponses peuvent être correctes.
        """)

        reponses_intensite = st.multiselect(
        "I1 peut être calculée par :",
        [
            "I1 = U/(R1+R2+R3)",
            "I1 = I",
            "I1 = U/R1",
            "I1 = I2+I3"
        ]
    )

        bonnes_reponses_intensite = {
        "I1 = U/(R1+R2+R3)",
        "I1 = I"
    }

        if not st.session_state.validation_intensites:

            if st.button(
            "Valider les intensités",
            key="valider_intensites"
        ):

                if set(reponses_intensite) == bonnes_reponses_intensite:

                    st.session_state.score += 50
                    st.session_state.validation_intensites = True
                    st.rerun()

                else:

                    st.error("❌ Réponse incorrecte")

        else:

            st.success("✅ Bonne réponse")

            if st.button(
            "🔹 Calculer les intensités",
            key="calcul_intensites"
        ):

                st.session_state.afficher_intensites = True
                st.rerun()
    if st.session_state.afficher_intensites:
        st.markdown(f"""<div style="text-align:center;font-size:28px;font-weight:bold;
        padding:20px;">🎯 Quiz terminé<br><br>Score : {st.session_state.score:.0f} %<br><br>
        {"Excellent !" if st.session_state.score == 100 else "À retravailler"}</div>
        """,unsafe_allow_html=True)
        
if __name__ == "__main__":
    afficher()
