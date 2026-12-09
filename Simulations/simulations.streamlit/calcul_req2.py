import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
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
    return (couleurs[d1],couleurs[d2],couleurs[mult],"gold")
# ==================================
# Dessin résistance
# ==================================
def dessiner_resistance(ax, x, y, valeur, nom):
    c1, c2, c3, c4 = code_couleur(valeur)
    ax.add_patch(plt.Rectangle((x, y - 0.25),2,0.5,facecolor="#F5DEB3",edgecolor="black",linewidth=2))
    bandes = [(c1, x + 0.3),(c2, x + 0.7),(c3, x + 1.1),(c4, x + 1.6)]
    for couleur, xpos in bandes:
        ax.add_patch(plt.Rectangle((xpos, y - 0.25),0.08,0.5,color=couleur))
    ax.text(x + 1,y + 0.55,f"{nom}\n{valeur:.0f} Ω",ha="center",fontsize=10,fontweight="bold")
# ==================================
# Dessin ohmmètre
# ==================================
def dessiner_ohmmetre(ax, x, y, Req=None):
    cercle = plt.Circle((x, y),0.7,fill=False,linewidth=2,color="blue")
    ax.add_patch(cercle)
    ax.text(x,y + 0.2,"Ω",fontsize=18,fontweight="bold",ha="center")
    valeur = "?"
    if Req is not None:
        valeur = f"{Req:.2f}"
    ax.text(x,y - 0.25,valeur,fontsize=10,fontweight="bold",color="red",ha="center")
# ==================================
# Schéma série
# ==================================
def schema_serie(R1, R2, R3, Req):
    fig, ax = plt.subplots(figsize=(11, 4))
    ax.plot([0, 1], [0, 0], "k", linewidth=2)
    ax.plot([3, 4], [0, 0], "k", linewidth=2)
    ax.plot([6, 7], [0, 0], "k", linewidth=2)
    ax.plot([9, 10], [0, 0], "k", linewidth=2)
    dessiner_resistance(ax, 1, 0, R1, "R1")
    dessiner_resistance(ax, 4, 0, R2, "R2")
    dessiner_resistance(ax, 7, 0, R3, "R3")
    # Connexion ohmmètre
    ax.plot([0, 0], [0, -1], "b")
    ax.plot([10, 10], [0, -1], "b")
    ax.plot([0, 4.3], [-1, -1], "b")
    ax.plot([5.7, 10], [-1, -1], "b")
    dessiner_ohmmetre(ax,5,-1,Req)
    ax.set_xlim(-1, 11)
    ax.set_ylim(-2, 2)
    ax.axis("off")
    return fig
# ==================================
# Schéma parallèle
# ==================================
def schema_parallele(R1, R2, R3, Req):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot([0, 0], [0, 6], "k", linewidth=2)
    ax.plot([8, 8], [0, 6], "k", linewidth=2)
    # R1
    ax.plot([0, 3], [6, 6], "k", linewidth=2)
    ax.plot([5, 8], [6, 6], "k", linewidth=2)
    dessiner_resistance(ax,3,6,R1,"R1")
    # R2
    ax.plot([0, 3], [4, 4], "k", linewidth=2)
    ax.plot([5, 8], [4, 4], "k", linewidth=2)
    dessiner_resistance(ax,3,4,R2,"R2")
    # R3
    ax.plot([0, 3], [2, 2], "k", linewidth=2)
    ax.plot([5, 8], [2, 2], "k", linewidth=2)
    dessiner_resistance(ax,3,2,R3,"R3")
    # Connexion ohmmètre
    ax.plot([0, 0], [0, 0], "b")
    ax.plot([8, 8], [0, 0], "b")
    ax.plot([0, 3.3], [0, 0], "b")
    ax.plot([4.7, 8], [0, 0], "b")
    dessiner_ohmmetre(ax,4,0,Req)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-2, 6.5)
    ax.axis("off")
    return fig
# ==================================
# Montages mixtes
# ==================================
def schema_mixte1(R1, R2, R3, Req):
    fig, ax = plt.subplots(figsize=(12, 6))
    # Branche supérieure
    ax.plot([0, 1], [4, 4], "k", lw=2)
    dessiner_resistance(ax, 1, 4, R1, "R1")
    ax.plot([3, 5], [4, 4], "k", lw=2)
    dessiner_resistance(ax, 5, 4, R2, "R2")
    ax.plot([7, 8], [4, 4], "k", lw=2)
    # Branche inférieure
    ax.plot([0, 3], [1, 1], "k", lw=2)
    dessiner_resistance(ax, 3, 1, R3, "R3")
    ax.plot([5, 8], [1, 1], "k", lw=2)
    # Montants gauche et droite
    ax.plot([0, 0], [1, 4], "k", lw=2)
    ax.plot([8, 8], [1, 4], "k", lw=2)
    # Connexion de l'ohmmètre
    ax.plot([0, 0], [1, -1], "b", lw=2)
    ax.plot([8, 8], [1, -1], "b", lw=2)
    ax.plot([0, 3.3], [-1, -1], "b", lw=2)
    ax.plot([4.7, 8], [-1, -1], "b", lw=2)
    dessiner_ohmmetre(ax, 4, -1, Req)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-2, 6)
    ax.axis("off")
    return fig
def schema_mixte2(R1, R2, R3, Req):
    fig, ax = plt.subplots(figsize=(12, 6))
    # Entrée
    ax.plot([0, 1], [2, 2], "k", lw=2)
    # Noeud gauche
    ax.plot([1, 1], [1, 3], "k", lw=2)
    # Branches hautes
    dessiner_resistance(ax, 2, 3, R1, "R1")
    ax.plot([1, 2], [3, 3], "k", lw=2)
    ax.plot([4, 5], [3, 3], "k", lw=2)
    # Branches basses
    dessiner_resistance(ax, 2, 1, R2, "R2")
    ax.plot([1, 2], [1, 1], "k", lw=2)
    ax.plot([4, 5], [1, 1], "k", lw=2)
    # Noeud droit parallèle
    ax.plot([5, 5], [1, 3], "k", lw=2)
    # Liaison vers R3
    ax.plot([5, 6], [2, 2], "k", lw=2)
    dessiner_resistance(ax, 6, 2, R3, "R3")
    ax.plot([8, 10], [2, 2], "k", lw=2)
    # Bornes
    ax.plot(0, 2, "ko", ms=8)
    ax.plot(10, 2, "ko", ms=8)
    # Ohmmètre
    ax.plot([0, 0], [2, -1], "b", lw=2)
    ax.plot([10, 10], [2, -1], "b", lw=2)
    ax.plot([0, 4.3], [-1, -1], "b", lw=2)
    ax.plot([5.7, 10], [-1, -1], "b", lw=2)
    dessiner_ohmmetre(ax, 5, -1, Req)
    ax.set_xlim(-1, 11)
    ax.set_ylim(-2, 5)
    ax.axis("off")
    return fig
    # ==================================
    # Interface Streamlit
    # ==================================
def afficher():
    st.title("⚡ Résistance et Conductance")
    # -----------------------------
    # Variables de session
    # -----------------------------
    # ===============================
    if "mesures_parallele" not in st.session_state:
        st.session_state.mesures_parallele = []

    if "mesures_mixte1" not in st.session_state:
        st.session_state.mesures_mixte1 = []

    if "mesures_mixte2" not in st.session_state:
        st.session_state.mesures_mixte2 = []
    if "cours_valide" not in st.session_state:
        st.session_state.cours_valide = False

    if "calculer" not in st.session_state:
        st.session_state.calculer = False
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "question" not in st.session_state:
        st.session_state.question = 0

    if "mesures_serie" not in st.session_state:
        st.session_state.mesures_serie = []

    if "afficher_G" not in st.session_state:
        st.session_state.afficher_G = False
    # ============================
    # ESSENTIEL DU COURS + QCM
    # ============================
    if not st.session_state.cours_valide:
        st.header("📘 Essentiel du cours")
        st.markdown("""
**La résistance :**
- La **résistance électrique** (**R**) mesure l'aptitude d'un dipôle à s'opposer au passage du courant électrique.
- Elle s'exprime en **ohms** (**Ω**).

**La conductance :**
- La **conductance** (**G**) mesure l'aptitude d'un dipôle à conduire le courant électrique.
- Elle est l'inverse de la résistance : **G = 1 /R**
- **G** s'exprime en siemens (**S**)
- ✅ Plus la résistance est grande, plus la conductance est faible.
- **Exemples :**   **si**   R = 10 Ω ⟹ G = 0,1    **et si**  R = 100 Ω ⟹ G = 0,01 S""")
        st.subheader("Association en série")
        st.markdown("""
- Les résistances s'ajoutent. La résistance équivalente est donnée par :
**Req = R1 + R2**
- La conductance équivalente est :
**Geq = 1 / Req**
- ✅ La résistance équivalente est supérieure à la plus grande résistance.
""")
        st.subheader("Association en parallèle")
        st.markdown("""
- Les conductances s'ajoutent. La conductance équivalente est donnée par :
**Geq = G1 + G2 + G3**
- La résistance équivalente est :
**Req = 1 / Geq**
- ✅ La résistance équivalente est inférieure à la plus petite résistance.
""")
        st.subheader("Associations mixtes")
        st.code("""
        Pour calculer la résistance équivalente :
        1. Repérer les résistances en série ou en parallèle.
        2. Calculer leur équivalent.
        3. Recommencer jusqu'à obtenir une seule résistance.
        4. Vérifier la cohérence du résultat.""")
        st.subheader("✅ Vérification des connaissances")
        score = 0
        q1 = st.radio(
        "1) Dans une association série :",
        ["Les résistances s'ajoutent","Les conductances s'ajoutent",
        "Req est plus petite que toutes les résistances"],key="qcm1")
        q2 = st.radio(
        "2) Dans une association parallèle :",
        ["Les résistances s'ajoutent","Les conductances s'ajoutent",
        "Req est plus grande que toutes les résistances"],key="qcm2")
        q3 = st.radio(
        "3) Dans une association série :",
        ["La résistance équivalente est supérieure à la plus grande résistance",
        "La conductance équivalente est supérieure à la plus grande conductance",
        "La conductance équivalente est égale à la somme des conductances"],key="qcm3")
        q4 = st.radio(
        "4) Dans une association parallèle :",
        ["La résistance équivalente est supérieure à la plus grande résistance",
        "La conductance équivalente est inférieure à la plus grande conductance",
        "La conductance équivalente est égale à la somme des conductances"],key="qcm4")
        if st.button("Valider le QCM avant de continuer"):
            if q1 == "Les résistances s'ajoutent":
                score += 1
            if q2 == "Les conductances s'ajoutent":
                score += 1
            if q3 == "La résistance équivalente est supérieure à la plus grande résistance":
                score += 1
            if q4 == "La conductance équivalente est égale à la somme des conductances":
                score += 1
            if score == 4:
                st.success("✅ Bravo ! Vous pouvez maintenant commencer l'activité.")
                st.session_state.cours_valide = True
                st.session_state.question = 0
                st.rerun()
            else:
                st.error(f"❌ Score : {score}/4. Relisez le cours puis recommencez.")
        st.stop()
    # ============================
    # Saisie des résistances
    # ============================
    st.subheader("Valeurs des résistances")

    col1, col2, col3 = st.columns(3)

    with col1:
        R1 = st.slider(
            "R1 (Ω)",
            min_value=10,
            max_value=1000,
            value=100,
            step=10
        )

    with col2:
        R2 = st.slider(
            "R2 (Ω)",
            min_value=10,
            max_value=1000,
            value=220,
            step=10
        )

    with col3:
        R3 = st.slider(
            "R3 (Ω)",
            min_value=10,
            max_value=1000,
            value=330,
            step=10
        )

    # ============================
    # Les 4 questions
    # ============================
    questions = [
        {
            "nom": "Série",
            "bonnes_reponses": ["Req = R1 + R2 + R3"]
        },
        {
            "nom": "Parallèle",
            "bonnes_reponses": ["Req = 1/(G1+G2+G3)"]
        },
        {
            "nom": "(R1 + R2) // R3",
            "bonnes_reponses": ["Req = 1/(1/(R1+R2) + G3)"]
        },
        {
            "nom": "(R1 // R2) + R3",
            "bonnes_reponses": ["Req = 1/(G1 + G2) + R3"]
        }
    ]

    # ============================
    # Fin du quiz
    # ============================
    if st.session_state.question >= len(questions):
        st.balloons()
        st.success(
            "✅ Activité terminée ! Vous avez étudié les quatre montages."
        )
        return

    # ============================
    # Question courante
    # ============================
    montage = questions[st.session_state.question]["nom"]

    # ============================
    # Calcul de Req et de Geq
    # ============================
    G1 = 1 / R1
    G2 = 1 / R2
    G3 = 1 / R3

    if montage == "Série":
        Req = R1 + R2 + R3

    elif montage == "Parallèle":
        Geq = G1 + G2 + G3
        Req = 1 / Geq

    elif montage == "(R1 + R2) // R3":
        R1_2 = R1 + R2
        G1_2 = 1 / R1_2
        Geq = G1_2 + G3
        Req = 1 / Geq

    elif montage == "(R1 // R2) + R3":
        G1II2 = G1 + G2
        R1II2 = 1 / G1II2
        Req = R1II2 + R3


    # ============================
    # Affichage de Req dans le schéma
    # ============================
    Req_affiche = Req

    if montage == "Série":
        fig = schema_serie(R1, R2, R3, Req_affiche)

    elif montage == "Parallèle":
        fig = schema_parallele(R1, R2, R3, Req_affiche)

    elif montage == "(R1 + R2) // R3":
        fig = schema_mixte1(R1, R2, R3, Req_affiche)

    elif montage == "(R1 // R2) + R3":
        fig = schema_mixte2(R1, R2, R3, Req_affiche)

    st.pyplot(fig)
    plt.close(fig)

    st.markdown(
        "Modifiez les résistances avec les curseurs puis cliquez sur **Ajouter mesure**"
    )

    # ============================
    # Choix du tableau de mesures
    # ============================
    if montage == "Série":
        mesures = st.session_state.mesures_serie

    elif montage == "Parallèle":
        mesures = st.session_state.mesures_parallele

    elif montage == "(R1 + R2) // R3":
        mesures = st.session_state.mesures_mixte1

    elif montage == "R1 // R2) + R3":
        mesures = st.session_state.mesures_mixte2

    # ============================
    # Boutons mesures
    # ============================
    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:

        if st.button(
            "➕ Ajouter la mesure",
            use_container_width=True
        ):

            if len(mesures) < 4:

                mesures.append({
                    "R1": R1,
                    "R2": R2,
                    "R3": R3,
                    "Req": round(Req, 2)
                })

            else:
                st.warning(
                    "Le tableau est déjà complet (4 essais)."
                )

    with col_btn2:

        if st.button(
            "🗑️ Effacer les mesures",
            use_container_width=True
        ):

            mesures.clear()

            if montage == "Parallèle":
                st.session_state.afficher_G = False
                st.session_state.gr_valide = False

            st.rerun()

    # ============================
    # Tableau d'observation
    # ============================
    st.subheader("🔍 Tableau d'observation")

    tableau = []

    for i in range(4):

        if i < len(mesures):

            m = mesures[i]

            if montage == "Parallèle" and st.session_state.afficher_G:

                G1_mes = round(1000 / m["R1"], 2)
                G2_mes = round(1000 / m["R2"], 2)
                G3_mes = round(1000 / m["R3"], 2)

                Geq_mes = round(
                    G1_mes + G2_mes + G3_mes,
                    2
                )

                tableau.append({
                    "Essai": i + 1,
                    "G1 (mS)": G1_mes,
                    "G2 (mS)": G2_mes,
                    "G3 (mS)": G3_mes,
                    "Geq (mS)": Geq_mes
                })

            else:

                tableau.append({
                    "Essai": i + 1,
                    "R1 (Ω)": int(m["R1"]),
                    "R2 (Ω)": int(m["R2"]),
                    "R3 (Ω)": int(m["R3"]),
                    "Req (Ω)": round(m["Req"], 2)
                })

        else:

            if montage == "Parallèle" and st.session_state.afficher_G:

                tableau.append({
                    "Essai": i + 1,
                    "G1 (mS)": "",
                    "G2 (mS)": "",
                    "G3 (mS)": "",
                    "Geq (mS)": ""
                })

            else:

                tableau.append({
                    "Essai": i + 1,
                    "R1 (Ω)": "",
                    "R2 (Ω)": "",
                    "R3 (Ω)": "",
                    "Req (Ω)": ""
                })

    df = pd.DataFrame(tableau)

    st.dataframe(
        df.style
        .format({
            "Req (Ω)": lambda x: f"{x:.2f}" if x != "" else "",
            "G1 (mS)": lambda x: f"{x:.2f}" if x != "" else "",
            "G2 (mS)": lambda x: f"{x:.2f}" if x != "" else "",
            "G3 (mS)": lambda x: f"{x:.2f}" if x != "" else "",
            "Geq (mS)": lambda x: f"{x:.2f}" if x != "" else ""
        })
        .set_properties(**{"text-align": "center"}),
        hide_index=True,
        use_container_width=True
    )

    # ============================
    # Recherche de relation
    # ============================
    if montage != "Parallèle":

        st.subheader("📝 Relation observée")

        relation = st.text_input(
            "À partir du tableau, écrivez la relation entre R1, R2, R3 et Req :",
            key=f"relation_{st.session_state.question}"
        )

        if st.button("✅ Vérifier la relation"):

            texte = relation.replace(" ", "").lower()

            if montage == "Série":
                solutions = ["req=r1+r2+r3"]

            elif montage == "(R1 + R2) // R3":
                solutions = ["req=1/(1/(r1+r2)+1/r3)"]

            else:
                solutions = ["req=(r1*r2)/(r1+r2)+r3"]

            if texte in solutions:

                st.success("✅ Bravo ! Les résistances s'ajoutent.")

                st.latex(
                    r"R_{eq}=R_1+R_2+R_3"
                )


            else:
                st.error("❌ Relation incorrecte")

    else:

        st.subheader("🧐 Recherche de la relation")

        reponse = st.radio(
            "La relation suivante est-elle vérifiée ?",
            ["Req = R1 + R2 + R3", "Non"],
            key="test_parallele"
        )

        if reponse == "Req = R1 + R2 + R3":

            st.warning(
                "Vérifiez avec les valeurs du tableau : cette relation ne fonctionne pas."
            )

        relation_GR = st.text_input(
            "Quelle est la relation entre la conductance G et la résistance R ?",
            key="relation_GR"
        )

        if st.button("✅ Vérifier G et R"):

            texte = relation_GR.replace(" ", "").lower()

            if texte in ["g=1/r", "g=1÷r"]:

                st.success("✅ Correct : G = 1/R")
                st.session_state.gr_valide = True

            else:

                st.error("❌ On rappelle que G = 1/R.")

        if st.session_state.gr_valide:

            if not st.session_state.afficher_G:

                if st.button(
                    "🔄 Remplacer les résistances par les conductances"
                ):
                    st.session_state.afficher_G = True
                    st.rerun()

            st.info(
                "Comparez Geq avec G1, G2 et G3 puis recherchez une relation."
            )

            relation_G = st.text_input(
                "Relation observée :",
                key="relation_G"
            )

            if st.button(
                "✅ Vérifier la relation des conductances"
            ):

                texte = relation_G.replace(" ", "").lower()

                if texte == "geq=g1+g2+g3":

                    st.success(
                        "✅ Bravo ! Les conductances s'ajoutent."
                    )

                    st.latex(
                        r"G_{eq}=G_1+G_2+G_3"
                    )

                    st.latex(
                        r"\frac{1}{R_{eq}}=\frac{1}{R_1}+\frac{1}{R_2}+\frac{1}{R_3}"
                    )

                else:

                    st.error("❌ Relation incorrecte.")

    st.divider()

    if st.session_state.question == 3:

        if st.button("🏁 Terminer"):
            st.session_state.question += 1
            st.rerun()

    else:

        if st.button("➡️ Montage suivant"):

            st.session_state.afficher_G = False
            st.session_state.gr_valide = False

            st.session_state.question += 1
            st.rerun()


if __name__ == "__main__":
        afficher()