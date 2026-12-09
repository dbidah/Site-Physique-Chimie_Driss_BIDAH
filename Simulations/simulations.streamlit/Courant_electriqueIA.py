import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import time
st.set_page_config(
    page_title="⚡ Intensité du courant électrique",
    layout="wide"
)

st.title("⚡ Intensité du courant électrique")

# ==========================================
# NAVIGATION ENTRE LES ETAPES
# ==========================================
if "question" not in st.session_state:
    st.session_state.question = 0
# ==========================================
# VARIABLES DE SESSION
# ==========================================
if "sens_valide" not in st.session_state:
    st.session_state.sens_valide = False

if "unicite_valide" not in st.session_state:
    st.session_state.unicite_valide = False

if "noeuds_valide" not in st.session_state:
    st.session_state.noeuds_valide = False

if "mesures_unicite" not in st.session_state:
    st.session_state.mesures_unicite = []

if "mesures_noeuds" not in st.session_state:
    st.session_state.mesures_noeuds = []

if "qcm_valide" not in st.session_state:
    st.session_state.qcm_valide = False
# ==========================================
# COURS
# ==========================================
if st.session_state.question == 0:
    st.header("📘 Le courant électrique")
    st.markdown("""
    ### À retenir
    - L'intensité du courant se note **I**.
    - Elle se mesure avec un **ampèremètre**.
    - Son unité est l'**ampère (A)**.
    - Le courant électrique circule de la borne **+** vers la borne **−** du générateur.""")
    st.divider()
    # ==================================================
    # MONTAGE EN SÉRIE
    # ==================================================

    st.subheader("🔴 Circuit en série")

    st.markdown("""
    Dans un circuit en série, le courant ne possède qu'un seul chemin.
    Il circule de la borne **+** vers la borne **−** du générateur.
    """)

    fig, ax = plt.subplots(figsize=(10, 3))

    ax.plot([1, 9], [2, 2], "black", lw=3)
    ax.plot([9, 9], [2, 0], "black", lw=3)
    ax.plot([9, 1], [0, 0], "black", lw=3)
    ax.plot([1, 1], [0, 2], "black", lw=3)

    ax.text(5, 2.3, "💡", fontsize=22, ha="center")
    ax.text(5, -0.5, "➕ G ➖", fontsize=14, ha="center")

    for x in np.arange(1.5, 8.5, 1):
        ax.arrow(
            x, 2,
            0.5, 0,
            head_width=0.1,
            head_length=0.2,
            color="red",
            length_includes_head=True
        )

    for y in np.arange(1.8, 0.2, -0.4):
        ax.arrow(
            9, y,
            0, -0.3,
            head_width=0.12,
            head_length=0.1,
            color="red",
            length_includes_head=True
        )

    for x in np.arange(8.5, 1.5, -1):
        ax.arrow(
            x, 0,
            -0.5, 0,
            head_width=0.1,
            head_length=0.2,
            color="red",
            length_includes_head=True
        )

    for y in np.arange(0.2, 1.8, 0.4):
        ax.arrow(
            1, y,
            0, 0.3,
            head_width=0.12,
            head_length=0.1,
            color="red",
            length_includes_head=True
        )

    ax.set_xlim(0, 10)
    ax.set_ylim(-1, 3)
    ax.axis("off")

    st.pyplot(fig)

    st.info(
        "Le courant sort de la borne +, traverse tous les dipôles puis revient à la borne −."
    )

    st.divider()

    # ==================================================
    # MONTAGE AVEC DÉRIVATION
    # ==================================================

    st.subheader("🔵 Circuit avec dérivation")

    st.markdown("""
    Dans un circuit avec dérivation, le courant se partage dans plusieurs branches
    avant de se regrouper.
    """)

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    ax2.plot([1, 3], [2, 2], "black", lw=3)
    ax2.plot([3, 7], [3.5, 3.5], "black", lw=3)
    ax2.plot([3, 7], [2.0, 2.0], "black", lw=3)
    ax2.plot([3, 7], [0.5, 0.5], "black", lw=3)

    ax2.plot([3, 3], [0.5, 3.5], "black", lw=3)
    ax2.plot([7, 7], [0.5, 3.5], "black", lw=3)

    ax2.plot([7, 9], [2, 2], "black", lw=3)

    ax2.text(5, 3.8, "💡", fontsize=20, ha="center")
    ax2.text(5, 2.3, "M", fontsize=16, ha="center")
    ax2.text(5, 0.8, "💡", fontsize=20, ha="center")

    ax2.text(1.8, 1.3, "➕ G ➖", fontsize=14)

    ax2.arrow(
        1.5, 2, 1.0, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax2.arrow(
        3.5, 3.5, 1.5, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax2.arrow(
        3.5, 2.0, 1.5, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax2.arrow(
        3.5, 0.5, 1.5, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax2.arrow(
        7.2, 2, 1.0, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax2.set_xlim(0, 10)
    ax2.set_ylim(-0.5, 4.5)
    ax2.axis("off")

    st.pyplot(fig2)

    st.info(
        "Au niveau du premier nœud, le courant se partage dans les différentes branches puis se regroupe au second nœud."
    )

    st.divider()

    # ==================================================
    # CIRCUIT EN SÉRIE ANIMÉ
    # ==================================================

    st.subheader("🔴 Circuit en série animé")

    st.markdown("""
    Dans un circuit en série, le courant ne possède qu'un seul chemin.

    Les points rouges représentent le déplacement du courant électrique.
    """)

    animation = st.empty()

    for t in range(60):

        fig, ax = plt.subplots(figsize=(10, 3))

        ax.plot([1, 9], [2, 2], "black", lw=3)
        ax.plot([9, 9], [2, 0], "black", lw=3)
        ax.plot([9, 1], [0, 0], "black", lw=3)
        ax.plot([1, 1], [0, 2], "black", lw=3)

        ax.text(5, 2.35, "💡", fontsize=24, ha="center")
        ax.text(5, -0.55, "➕ G ➖", fontsize=14, ha="center")

        for k in range(12):

            p = (t * 0.2 + k * 1.8) % 20

            if p < 8:
                x = 1 + p
                y = 2

            elif p < 10:
                x = 9
                y = 2 - (p - 8)

            elif p < 18:
                x = 9 - (p - 10)
                y = 0

            else:
                x = 1
                y = p - 18

            ax.scatter(
                x,
                y,
                color="red",
                s=60
            )

        ax.set_xlim(0, 10)
        ax.set_ylim(-1, 3)
        ax.axis("off")

        animation.pyplot(fig)

        plt.close(fig)

        time.sleep(0.05)

    st.subheader("🔵 Circuit avec dérivation animé")

    st.markdown("""
    Le courant sort de la borne + du générateur,
    se partage dans les différentes branches puis
    se regroupe avant de revenir à la borne −.
    """)

    animation2 = st.empty()

    for t in range(80):

        fig, ax = plt.subplots(figsize=(10, 5))

        # ==========================
        # FILS DU CIRCUIT
        # ==========================

        ax.plot([1, 3], [2, 2], "black", lw=3)

        ax.plot([3, 3], [0.5, 3.5], "black", lw=3)
        ax.plot([7, 7], [0.5, 3.5], "black", lw=3)

        ax.plot([3, 7], [3.5, 3.5], "black", lw=3)
        ax.plot([3, 7], [2.0, 2.0], "black", lw=3)
        ax.plot([3, 7], [0.5, 0.5], "black", lw=3)

        ax.plot([7, 9], [2, 2], "black", lw=3)

        # ==========================
        # GENERATEUR
        # ==========================

        ax.text(1.2, 1.2, "➕ G ➖", fontsize=14)

        # ==========================
        # DIPÔLES
        # ==========================

        ax.text(5, 3.8, "💡", fontsize=22, ha="center")
        ax.text(5, 2.3, "M", fontsize=18, ha="center")
        ax.text(5, 0.8, "💡", fontsize=22, ha="center")

        # ==========================
        # NOEUDS
        # ==========================

        ax.scatter([3, 7], [2, 2], s=80, color="black")

        # ==========================
        # COURANT AVANT LE NOEUD
        # ==========================

        for k in range(3):

            xp = 1 + ((t * 0.08 + k * 0.6) % 2)

            ax.scatter(
                xp,
                2,
                s=90,
                color="red"
            )

        # ==========================
        # BRANCHE HAUTE
        # ==========================

        for k in range(4):

            x = 3 + ((t * 0.10 + k) % 4)

            ax.scatter(
                x,
                3.5,
                s=90,
                color="red"
            )

        # ==========================
        # BRANCHE CENTRALE
        # ==========================

        for k in range(4):

            x = 3 + ((t * 0.10 + k + 0.3) % 4)

            ax.scatter(
                x,
                2,
                s=90,
                color="red"
            )

        # ==========================
        # BRANCHE BASSE
        # ==========================

        for k in range(4):

            x = 3 + ((t * 0.10 + k + 0.6) % 4)

            ax.scatter(
                x,
                0.5,
                s=90,
                color="red"
            )

        # ==========================
        # COURANT APRES LE NOEUD
        # ==========================

        for k in range(3):

            xr = 7 + ((t * 0.08 + k * 0.6) % 2)

            ax.scatter(
                xr,
                2,
                s=90,
                color="red"
            )

        # ==========================
        # FLECHES DU COURANT
        # ==========================

        ax.arrow(
            2, 2,
            0.6, 0,
            head_width=0.15,
            head_length=0.2,
            color="red",
            linewidth=2
        )

        ax.arrow(
            4.2, 3.5,
            0.8, 0,
            head_width=0.12,
            head_length=0.2,
            color="red",
            linewidth=2
        )

        ax.arrow(
            4.2, 2,
            0.8, 0,
            head_width=0.12,
            head_length=0.2,
            color="red",
            linewidth=2
        )

        ax.arrow(
            4.2, 0.5,
            0.8, 0,
            head_width=0.12,
            head_length=0.2,
            color="red",
            linewidth=2
        )

        ax.arrow(
            7.4, 2,
            0.8, 0,
            head_width=0.15,
            head_length=0.2,
            color="red",
            linewidth=2
        )

        # ==========================
        # MISE EN FORME
        # ==========================

        ax.set_xlim(0, 10)
        ax.set_ylim(-0.5, 4.5)
        ax.axis("off")

        animation2.pyplot(fig)

        plt.close(fig)

        time.sleep(0.05)

    st.success(
        "✅ Le courant sort de la borne +, se partage dans les branches au premier nœud puis se regroupe au second nœud avant de revenir à la borne −."
    )

    st.divider()

    if st.button("➡️ Passer au QCM"):
        st.session_state.question += 1
        st.rerun()
# ==========================================
# QCM
# ==========================================

elif st.session_state.question == 1:

    st.header("✅ QCM : Le courant électrique")

    score = 0

    st.markdown("### Question 1")

    q1 = st.radio(
        "Le courant électrique circule :",
        [
            "De la borne + vers la borne −",
            "De la borne − vers la borne +",
            "Dans n'importe quel sens"
        ],
        key="q1"
    )

    if q1 == "De la borne + vers la borne −":
        score += 1

    st.divider()

    st.markdown("### Question 2")

    q2 = st.radio(
        "L'appareil qui mesure l'intensité du courant est :",
        [
            "Le voltmètre",
            "L'ampèremètre",
            "L'ohmmètre"
        ],
        key="q2"
    )

    if q2 == "L'ampèremètre":
        score += 1

    st.divider()

    st.markdown("### Question 3")

    q3 = st.radio(
        "L'unité de l'intensité du courant est :",
        [
            "Le volt (V)",
            "L'ohm (Ω)",
            "L'ampère (A)"
        ],
        key="q3"
    )

    if q3 == "L'ampère (A)":
        score += 1

    st.divider()

    st.markdown("### Question 4")

    q4 = st.radio(
        "Dans un circuit sans dérivation, le courant :",
        [
            "Est identique en tout point",
            "Diminue à chaque dipôle",
            "Augmente à chaque dipôle"
        ],
        key="q4"
    )

    if q4 == "Est identique en tout point":
        score += 1

    st.divider()

    st.markdown("### Question 5")

    q5 = st.radio(
        "Dans un circuit avec dérivations, le courant :",
        [
            "Se partage dans les différentes branches",
            "S'arrête au niveau du nœud",
            "Devient toujours égal à zéro"
        ],
        key="q5"
    )

    if q5 == "Se partage dans les différentes branches":
        score += 1

    st.divider()

    if st.button("✅ Corriger le QCM"):

        st.info(f"Score obtenu : {score}/5")

        if score == 5:

            st.success(
                "🎉 Excellent ! Toutes les réponses sont correctes."
            )

        elif score >= 3:

            st.success(
                "👍 Bon travail ! Tu peux poursuivre l'activité."
            )

        else:

            st.warning(
                "📚 Relis le cours avant de poursuivre."
            )

        st.session_state.qcm_valide = True

    # ==========================================
    # NAVIGATION
    # ==========================================

    if st.session_state.qcm_valide:

        if st.button("➡️ Commencer la Simulation 1"):

            st.session_state.question = 2
            st.rerun()

# ==========================================
# SIMULATION 1 : SENS DU COURANT
# ==========================================

elif st.session_state.question == 2:

    st.header("🟡 Simulation 1 : Sens du courant")

# ==========================================
# SIMULATION 2 : UNICITE DU COURANT
# ==========================================

elif st.session_state.question == 3:

    st.header("🔴 Simulation 2 : Unicité du courant")

# ==========================================
# SIMULATION 3 : LOI DES NOEUDS
# ==========================================

elif st.session_state.question == 4:

    st.header("🔵 Simulation 3 : Loi des nœuds")

# ==========================================
# BILAN
# ==========================================

elif st.session_state.question == 5:

    st.header("🏆 Bilan")


# ==========================================
# SIMULATION 1
# ==========================================

elif st.session_state.question == 2:

    st.header("🟡 Simulation 1 : Déterminer le sens du courant")

    st.markdown("""
    ### Consigne

    Observe le circuit ci-dessous.

    Choisis le sens du courant dans chaque portion du circuit.

    Rappel : le courant circule de la borne **+** vers la borne **−** du générateur.
    """)

    # ==========================
    # SCHEMA
    # ==========================

    fig, ax = plt.subplots(figsize=(10, 6))

    # Générateur
    ax.text(1, 2, "➕ G ➖", fontsize=16)

    # Fils
    ax.plot([2, 4], [2, 2], "black", lw=3)

    ax.plot([4, 4], [1, 4], "black", lw=3)
    ax.plot([8, 8], [1, 4], "black", lw=3)

    ax.plot([4, 8], [4, 4], "black", lw=3)
    ax.plot([4, 8], [2.5, 2.5], "black", lw=3)
    ax.plot([4, 8], [1, 1], "black", lw=3)

    ax.plot([8, 10], [2, 2], "black", lw=3)

    # Dipôles
    ax.text(6, 4.2, "💡", fontsize=25, ha="center")
    ax.text(6, 2.7, "M", fontsize=18, ha="center")
    ax.text(6, 1.2, "💡", fontsize=25, ha="center")

    # Nœuds
    ax.scatter([4, 8], [2, 2], s=100, color="black")

    ax.set_xlim(0, 11)
    ax.set_ylim(0, 5)

    ax.axis("off")

    st.pyplot(fig)

    # ==========================
    # QUESTIONS
    # ==========================

    entree = st.radio(
        "Sens avant le premier nœud",
        ["→", "←"],
        key="entree_courant"
    )

    branche_haut = st.radio(
        "Sens dans la branche supérieure",
        ["→", "←"],
        key="haut_courant"
    )

    branche_milieu = st.radio(
        "Sens dans la branche centrale",
        ["→", "←"],
        key="milieu_courant"
    )

    branche_bas = st.radio(
        "Sens dans la branche inférieure",
        ["→", "←"],
        key="bas_courant"
    )

    sortie = st.radio(
        "Sens après le second nœud",
        ["→", "←"],
        key="sortie_courant"
    )

    # ==========================
    # VERIFICATION
    # ==========================

    if st.button("✅ Vérifier le sens du courant"):

        if (
            entree == "→"
            and branche_haut == "→"
            and branche_milieu == "→"
            and branche_bas == "→"
            and sortie == "→"
        ):

            st.success(
                "✔ Correct ! Le courant sort de la borne +, se partage dans les branches puis revient vers la borne −."
            )

            st.session_state.sens_valide = True

        else:

            st.error(
                "❌ Certaines flèches sont inversées. Reprends le schéma."
            )

    # ==========================
    # NAVIGATION
    # ==========================

    if st.session_state.sens_valide:

        if st.button("➡️ Simulation suivante"):

            st.session_state.question += 1
            st.rerun()

# ==========================================
# SIMULATION 2
# ==========================================

elif st.session_state.question == 3:

    if not st.session_state.sens_valide:
        st.warning("Valide d'abord la simulation précédente.")
        st.stop()

    st.header("🔴 Simulation 2 : Unicité du courant")

    st.markdown("""
    ### Objectif

    Mesurer l'intensité du courant en différents points d'un circuit
    ne comportant **aucune dérivation**.

    Fais varier l'intensité du générateur puis ajoute plusieurs mesures.
    """)

    # ==================================================
    # COURANT DU GENERATEUR
    # ==================================================

    I = st.slider(
        "Intensité du générateur (A)",
        0.1,
        5.0,
        1.0,
        0.1
    )

    # ==================================================
    # AMPEREMETRES
    # ==================================================

    A = I
    A1 = I
    A2 = I
    A3 = I

    # ==================================================
    # SCHEMA
    # ==================================================

    fig, ax = plt.subplots(figsize=(12, 5))

    # Fils
    ax.plot([1, 11], [4, 4], "black", lw=3)
    ax.plot([11, 11], [4, 1], "black", lw=3)
    ax.plot([11, 1], [1, 1], "black", lw=3)
    ax.plot([1, 1], [1, 4], "black", lw=3)

    # Ampèremètres
    amperemetres = [
        (2, 4, "A"),
        (5, 4, "A1"),
        (9, 4, "A2"),
        (6, 1, "A3")
    ]

    for x, y, nom in amperemetres:

        cercle = plt.Circle(
            (x, y),
            0.4,
            fill=False,
            linewidth=2,
            color="red"
        )

        ax.add_patch(cercle)

        ax.text(
            x,
            y + 0.1,
            "A",
            fontsize=14,
            fontweight="bold",
            ha="center"
        )

        if nom == "A":
            valeur = A

        elif nom == "A1":
            valeur = A1

        elif nom == "A2":
            valeur = A2

        else:
            valeur = A3

        ax.text(
            x,
            y - 0.15,
            f"{valeur:.2f}",
            fontsize=9,
            color="blue",
            ha="center"
        )

    # Lampe
    ax.text(7, 4.35, "💡", fontsize=25)

    # Moteur
    ax.text(9, 1.2, "M", fontsize=18)

    # Générateur
    ax.text(3.5, 1.2, "➕ G ➖", fontsize=14)

    # Flèches du courant
    ax.arrow(
        2.8, 4,
        1, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        6, 4,
        1, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        10.5, 3.5,
        0, -1,
        head_width=0.12,
        head_length=0.15,
        color="red"
    )

    ax.arrow(
        9, 1,
        -1, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        2, 1,
        -0.5, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)
    ax.axis("off")

    st.pyplot(fig)

    # ==================================================
    # VALEURS DES AMPEREMETRES
    # ==================================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("A", f"{A:.2f} A")
    col2.metric("A1", f"{A1:.2f} A")
    col3.metric("A2", f"{A2:.2f} A")
    col4.metric("A3", f"{A3:.2f} A")

    st.divider()

    # ==================================================
    # TABLEAU DE MESURES
    # ==================================================

    if st.button("➕ Ajouter la mesure"):

        st.session_state.mesures_unicite.append(
            {
                "A": round(A, 2),
                "A1": round(A1, 2),
                "A2": round(A2, 2),
                "A3": round(A3, 2)
            }
        )

    if len(st.session_state.mesures_unicite) > 0:

        df = pd.DataFrame(
            st.session_state.mesures_unicite
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    st.divider()

    # ==================================================
    # RECHERCHE DE LA RELATION
    # ==================================================

    relation = st.text_input(
        "Quelle relation relie A, A1, A2 et A3 ?"
    )

    if st.button("✅ Vérifier la relation"):

        texte = (
            relation
            .replace(" ", "")
            .upper()
        )

        if texte in [
            "A=A1=A2=A3",
            "A1=A2=A3=A"
        ]:

            st.success(
                "✔ Correct ! L'intensité est identique en tout point d'un circuit sans dérivation."
            )

            st.session_state.unicite_valide = True

        else:

            st.error(
                "❌ Ce n'est pas la relation observée dans le tableau."
            )

    # ==================================================
    # NAVIGATION
    # ==================================================

    if st.session_state.unicite_valide:

        if st.button("➡️ Simulation suivante"):

            st.session_state.question += 1
            st.rerun()
# ==========================================
# SIMULATION 3
# ==========================================

elif st.session_state.question == 4:

    if not st.session_state.unicite_valide:
        st.warning(
            "Valide d'abord la simulation précédente."
        )
        st.stop()

    st.header("🔵 Simulation 3 : Loi des nœuds")

    st.markdown("""
    ### Objectif

    Étudier la répartition du courant dans un circuit comportant plusieurs dérivations.

    Modifie les courants dans les trois branches puis observe les mesures des ampèremètres.
    """)

    # ==================================================
    # CURSEURS
    # ==================================================

    I1 = st.slider(
        "Courant dans la branche 1 (A)",
        0.1,
        3.0,
        1.0,
        0.1
    )

    I2 = st.slider(
        "Courant dans la branche 2 (A)",
        0.1,
        3.0,
        0.8,
        0.1
    )

    I3 = st.slider(
        "Courant dans la branche 3 (A)",
        0.1,
        3.0,
        0.6,
        0.1
    )

    # ==================================================
    # CALCUL
    # ==================================================

    I = I1 + I2 + I3

    # ==================================================
    # SCHEMA
    # ==================================================

    fig, ax = plt.subplots(figsize=(12, 6))

    # Branche principale
    ax.plot([1, 3], [3, 3], "black", lw=3)

    # Nœuds verticaux
    ax.plot([3, 3], [1, 5], "black", lw=3)
    ax.plot([9, 9], [1, 5], "black", lw=3)

    # Branches
    ax.plot([3, 9], [5, 5], "black", lw=3)
    ax.plot([3, 9], [3, 3], "black", lw=3)
    ax.plot([3, 9], [1, 1], "black", lw=3)

    # Retour
    ax.plot([9, 11], [3, 3], "black", lw=3)

    # Noeuds
    ax.scatter([3, 9], [3, 3], color="black", s=100)

    # Générateur
    ax.text(1.3, 2.2, "➕ G ➖", fontsize=15)

    # Dipôles
    ax.text(6, 5.3, "💡", fontsize=25, ha="center")
    ax.text(6, 3.3, "M", fontsize=18, ha="center")
    ax.text(6, 1.3, "💡", fontsize=25, ha="center")

    # Ampèremètre principal
    cercle = plt.Circle(
        (2, 3),
        0.4,
        fill=False,
        color="red",
        linewidth=2
    )

    ax.add_patch(cercle)

    ax.text(
        2,
        3.1,
        "A",
        ha="center",
        fontsize=14,
        fontweight="bold"
    )

    ax.text(
        2,
        2.8,
        f"{I:.2f}",
        ha="center",
        fontsize=9,
        color="blue"
    )

    # A1
    cercle = plt.Circle(
        (5, 5),
        0.4,
        fill=False,
        color="red",
        linewidth=2
    )

    ax.add_patch(cercle)

    ax.text(5, 5.1, "A1", ha="center", fontsize=10)
    ax.text(5, 4.75, f"{I1:.2f}", ha="center", fontsize=8, color="blue")

    # A2
    cercle = plt.Circle(
        (5, 3),
        0.4,
        fill=False,
        color="red",
        linewidth=2
    )

    ax.add_patch(cercle)

    ax.text(5, 3.1, "A2", ha="center", fontsize=10)
    ax.text(5, 2.75, f"{I2:.2f}", ha="center", fontsize=8, color="blue")

    # A3
    cercle = plt.Circle(
        (5, 1),
        0.4,
        fill=False,
        color="red",
        linewidth=2
    )

    ax.add_patch(cercle)

    ax.text(5, 1.1, "A3", ha="center", fontsize=10)
    ax.text(5, 0.75, f"{I3:.2f}", ha="center", fontsize=8, color="blue")

    # Flèches
    ax.arrow(
        1.5, 3,
        0.8, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        6.5, 5,
        1, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        6.5, 3,
        1, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        6.5, 1,
        1, 0,
        head_width=0.12,
        head_length=0.2,
        color="red"
    )

    ax.arrow(
        9.3, 3,
        1, 0,
        head_width=0.15,
        head_length=0.2,
        color="red"
    )

    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis("off")

    st.pyplot(fig)

    # ==================================================
    # AFFICHAGE DES VALEURS
    # ==================================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("I", f"{I:.2f} A")
    col2.metric("I1", f"{I1:.2f} A")
    col3.metric("I2", f"{I2:.2f} A")
    col4.metric("I3", f"{I3:.2f} A")

    st.divider()

    # ==================================================
    # AJOUT MESURE
    # ==================================================

    if st.button("➕ Ajouter la mesure"):

        st.session_state.mesures_noeuds.append(
            {
                "I1": round(I1, 2),
                "I2": round(I2, 2),
                "I3": round(I3, 2),
                "I": round(I, 2)
            }
        )

    if len(st.session_state.mesures_noeuds) > 0:

        df = pd.DataFrame(
            st.session_state.mesures_noeuds
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    st.divider()

    # ==================================================
    # QUESTION INTERMEDIAIRE
    # ==================================================

    reponse = st.radio(
        "La relation I = I1 = I2 = I3 est-elle vérifiée ?",
        ["Oui", "Non"]
    )

    if st.button("✅ Vérifier la réponse"):

        if reponse == "Non":

            st.success(
                "✔ Exact. Les intensités ne sont pas égales dans un circuit comportant des dérivations."
            )

        else:

            st.error(
                "❌ Observe les mesures des ampèremètres."
            )

    st.divider()

    # ==================================================
    # RECHERCHE DE LA RELATION
    # ==================================================

    relation = st.text_input(
        "Écris la relation observée entre I, I1, I2 et I3"
    )

    if st.button("✅ Vérifier la relation finale"):

        texte = relation.replace(" ", "").upper()

        if texte in [
            "I=I1+I2+I3",
            "I1+I2+I3=I"
        ]:

            st.success(
                "✔ Correct ! Au niveau d'un nœud, l'intensité dans la branche principale est égale à la somme des intensités dans les branches dérivées."
            )

            st.session_state.noeuds_valide = True

        else:

            st.error(
                "❌ Cette relation ne correspond pas aux mesures du tableau."
            )

    # ==================================================
    # NAVIGATION
    # ==================================================

    if st.session_state.noeuds_valide:

        if st.button("🏁 Terminer l'activité"):

            st.session_state.question += 1
            st.rerun()

# ==========================================
# BILAN
# ==========================================

elif st.session_state.question == 5:

    if not st.session_state.noeuds_valide:
        st.warning(
            "Valide d'abord la simulation précédente."
        )
        st.stop()

    st.header("🏆 Bilan de l'activité")

    if (
        st.session_state.sens_valide
        and st.session_state.unicite_valide
        and st.session_state.noeuds_valide
    ):

        st.success(
            "🎉 Félicitations ! Tu as terminé toute l'activité."
        )

    else:

        st.warning(
            "⚠️ Toutes les activités n'ont pas encore été validées."
        )

    st.divider()

    # ==========================================
    # LOI 1
    # ==========================================

    st.subheader("① Sens du courant électrique")

    st.info(
        "Le courant électrique circule de la borne positive (+) vers la borne négative (−) du générateur."
    )

    st.divider()

    # ==========================================
    # LOI 2
    # ==========================================

    st.subheader("② Loi d'unicité du courant")

    st.latex(r"I = I_1 = I_2 = I_3")

    st.success(
        "Dans un circuit sans dérivation, l'intensité du courant est la même en tout point du circuit."
    )

    st.divider()

    # ==========================================
    # LOI 3
    # ==========================================

    st.subheader("③ Loi des nœuds")

    st.latex(r"I = I_1 + I_2 + I_3")

    st.success(
        "Dans un circuit avec dérivations, l'intensité dans la branche principale est égale à la somme des intensités dans les branches dérivées."
    )

    st.divider()

    # ==========================================
    # TABLEAU RECAPITULATIF
    # ==========================================

    recap = pd.DataFrame(
        {
            "Situation": [
                "Circuit sans dérivation",
                "Circuit avec dérivations"
            ],
            "Relation": [
                "I = I1 = I2 = I3",
                "I = I1 + I2 + I3"
            ]
        }
    )

    st.dataframe(
        recap,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================================
    # APPRECIATION
    # ==========================================

    if (
        st.session_state.sens_valide
        and st.session_state.unicite_valide
        and st.session_state.noeuds_valide
    ):

        st.balloons()

        st.markdown("""
### 🥇 Activité terminée avec succès !

✅ Tu connais le sens conventionnel du courant.

✅ Tu sais que l'intensité est identique dans un circuit sans dérivation.

✅ Tu sais appliquer la loi des nœuds dans un circuit avec dérivations.
        """)

