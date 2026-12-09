import streamlit as st
import matplotlib.pyplot as plt
import random
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
st.markdown("""""", unsafe_allow_html=True)
@st.cache_resource
def connecter_google_sheet():
    scope = ["https://www.googleapis.com/auth/spreadsheets","https://www.googleapis.com/auth/drive"]
    creds = Credentials.from_service_account_info(st.secrets["gcp_service_account"],scopes=scope)
    client = gspread.authorize(creds)
    feuille = client.open("Résultats courant électrique").sheet1
    return feuille
def enregistrer_resultat(nom,score_sens,score_relations,score_calculs,score_total):
    feuille = connecter_google_sheet()
    feuille.append_row([datetime.now().strftime("%d/%m/%Y %H:%M:%S"),nom,score_sens,score_relations,score_calculs,score_total])
def enregistrer_resultat(nom,score_sens,score_relations,score_calculs,score_total):
    feuille = connecter_google_sheet()
    feuille.append_row([datetime.now().strftime("%d/%m/%Y %H:%M:%S"),nom,score_sens,score_relations,score_calculs,score_total])
def afficher():
    if "qcm_rate" not in st.session_state:
        st.session_state.qcm_rate = False
    if "page" not in st.session_state:
        st.session_state.page = "cours"
        st.set_page_config(page_title="Le courant électrique",page_icon="⚡",layout="wide")
        st.title("⚡ Le courant électrique")
    if "score_qcm" not in st.session_state:
        st.session_state.score_qcm = 0
    if st.session_state.page == "cours":
        # ------------------------------------------------------------------
        # 1. Nature du courant électrique
        # ------------------------------------------------------------------
        st.subheader("1. Nature du courant électrique")
        st.write("Dans un métal, le courant électrique correspond à un déplacement ordonné des électrons libres. Les électrons circulent dans le sens inverse du courant.")
        fig, ax = plt.subplots(figsize=(8, 1))
        # conducteur
        ax.add_patch(plt.Rectangle((0, 0), 10, 1,facecolor="#f0f0f0",edgecolor="black",linewidth=2))
        # électrons
        positions = [8.5, 6.5, 4.5, 2.5]
        for x in positions:
            electron = Circle((x, 0.8), 0.15,color="blue")
            ax.add_patch(electron)
            ax.text(x, 0.8, "e⁻",color="white",ha="center",va="center",fontsize=8,fontweight="bold")
        positions = [8.5, 6.5, 4.5, 2.5]
        for x in positions:
            electron = Circle((x, 0.2), 0.15,color="blue")
            ax.add_patch(electron)
            ax.text(x, 0.2, "e⁻",color="white",ha="center",va="center",fontsize=8,fontweight="bold")
        # sens du courant
        ax.arrow(2.3, 0.45, 6, 0,head_width=0.12,head_length=0.4,fc="green",ec="green",linewidth=2)
        ax.text(5.5, 0.5,"Sens du courant",color="green",fontsize=8,fontweight="bold",ha="center")
        for x in [8, 6, 4, 2]:
            ax.arrow(x, 0.2, -0.5, 0,head_width=0.08,head_length=0.3,fc="blue",ec="blue")
        for x in [8, 6, 4, 2]:
            ax.arrow(x, 0.8, -0.5, 0,head_width=0.08,head_length=0.3,fc="blue",ec="blue")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 1)
        ax.axis("off")
        st.pyplot(fig)
        st.success("✅ Porteurs de charge : les électrons.")
        st.write("Dans une solution ionique, le courant électrique est dû au déplacement simultané des ions positifs (cations) et des ions négatifs (anions).")
        fig, ax = plt.subplots(figsize=(8, 1))
        # Récipient
        ax.add_patch(plt.Rectangle((0, 0.5), 10, 1,facecolor="#e8f8ff",edgecolor="black",linewidth=2))
        # Cations Na+
        for x in [2.3, 5, 7.7]:
            ion = Circle((x, 1.30), 0.15, color="red")
            ax.add_patch(ion)
            ax.text(x, 1.30, "Na⁺",color="white",fontsize=6,fontweight="bold",ha="center",va="center")
        # Anions Cl-
        for x in [2.3, 5, 7.7]:
            ion = Circle((x, 0.70), 0.15, color="blue")
            ax.add_patch(ion)
            ax.text(x, 0.70, "Cl⁻",color="white",fontsize=6,fontweight="bold",ha="center",va="center")
        # Déplacement des cations
        for x in [7.9, 5.2, 2.5]:
            ax.arrow(x, 1.30, 0.5, 0,head_width=0.08,head_length=0.30,fc="red",ec="red",linewidth=2)
        # Sens du courant
        ax.arrow(2.5, 1.0, 4.7, 0,head_width=0.10,head_length=0.30,fc="green",ec="green",linewidth=2)
        ax.text(5, 1.06,"Sens du courant",color="green",fontsize=8,fontweight="bold",ha="center")
        # Déplacement des anions
        for x in [7.5, 4.8, 2.1]:
            ax.arrow(x, 0.70, -0.5, 0,head_width=0.08,head_length=0.30,fc="blue",ec="blue",linewidth=2)
        # Limites optimisées
        ax.set_xlim(0, 10)
        ax.set_ylim(0.45, 1.55)
        ax.axis("off")
        # Suppression des marges
        fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
        st.pyplot(fig)
        st.success("✅ Porteurs de charge : les ions.")
        # ------------------------------------------------------------------
        # 2. Sens conventionnel du courant
        # ------------------------------------------------------------------
        st.subheader("2. Sens conventionnel du courant")
        st.markdown("Par convention, dans un circuit, le courant circule du pôle positif du générateur vers le pôle négatif.")
        # ------------------------------------------------------------------
        # 3. Quantité d'électricité
        # ------------------------------------------------------------------
        st.subheader("3. Quantité d'électricité")
        st.latex(r"Q=n\times e")
        st.write("**Q** : quantité d'électricité (C)   |   ""**n** : nombre d'électrons   |   ""**e** = 1,6 × 10⁻¹⁹ C")
        # ------------------------------------------------------------------
        # 4. Intensité du courant
        # ------------------------------------------------------------------
        st.subheader("4. Intensité du courant")
        st.latex(r"I=\frac{Q}{t}")
        st.write("**Q** : quantité d'électricité (C)   |   ""**I** : intensité du courant (A)   |   ""**t** : durée (s)")
        # ------------------------------------------------------------------
        # 5. Unicité du courant
        # ------------------------------------------------------------------
        st.subheader("5. Unicité du courant")
        st.markdown("Dans un circuit en série, les ampèremètres doivent toujours être branchés en série.")
        # ------------------------------------------------------------------
        # Schéma du circuit en série
        # ------------------------------------------------------------------
        fig, ax = plt.subplots(figsize=(10, 3))
        # --------------------------------------------------
        # Composants
        # --------------------------------------------------
        rA = 0.45  # rayon ampèremètre
        rL = 0.35  # rayon lampe
        # Positions
        A1 = (2, 0)
        A2 = (4.5, 2)
        A3 = (7, 0)
        L1 = (2.5, 2)
        L2 = (6.5, 2)
        # Pile
        pile_x = 4
        pile_y = -0.3
        pile_w = 1.5
        pile_h = 0.6
        # --------------------------------------------------
        # Fil du haut (découpé)
        # --------------------------------------------------
        ax.plot([0, L1[0]-rL], [2, 2], color="black", linewidth=3)
        ax.plot([L1[0]+rL, A2[0]-rA],[2, 2],color="black",linewidth=3)
        ax.plot([A2[0]+rA, L2[0]-rL],[2, 2],color="black",linewidth=3)
        ax.plot([L2[0]+rL, 9],[2, 2],color="black",linewidth=3)
        # --------------------------------------------------
        # Montants verticaux
        # --------------------------------------------------
        ax.plot([0, 0], [0, 2], color="black", linewidth=3)
        ax.plot([9, 9], [0, 2], color="black", linewidth=3)
        # --------------------------------------------------
        # Fil du bas (découpé)
        # --------------------------------------------------
        ax.plot([0, A1[0]-rA], [0, 0], color="black", linewidth=3)
        ax.plot([A1[0]+rA, pile_x],[0, 0],color="black",linewidth=3)
        ax.plot([pile_x+pile_w, A3[0]-rA],[0, 0],color="black",linewidth=3)
        ax.plot([A3[0]+rA, 9],[0, 0],color="black",linewidth=3)
        # --------------------------------------------------
        # Lampes
        # --------------------------------------------------
        for x, y, nom in [(L1[0], L1[1], "L1"),(L2[0], L2[1], "L2")]:
            lampe = Circle((x, y),rL,facecolor="yellow",edgecolor="black",linewidth=2)
            ax.add_patch(lampe)
            ax.text(x,y,nom,ha="center",va="center",fontsize=12,fontweight="bold")
        # --------------------------------------------------
        # Ampèremètres
        # --------------------------------------------------
        for x, y, nom in [(A1[0], A1[1], "A1"),(A2[0], A2[1], "A2"),(A3[0], A3[1], "A3")]:
            amp = Circle((x, y),rA,facecolor="#d0f0ff",edgecolor="black",linewidth=2)
            ax.add_patch(amp)
            ax.text(x,y,f"{nom}\n0,35 A",ha="center",va="center",fontsize=9,fontweight="bold")
        # --------------------------------------------------
        # Pile
        # --------------------------------------------------
        pile = Rectangle((pile_x, pile_y),pile_w,pile_h,facecolor="#eeeeee",edgecolor="black",linewidth=2)
        ax.add_patch(pile)
        ax.text(pile_x + pile_w/2,0,"Pile",ha="center",va="center",fontsize=11,fontweight="bold")
        ax.text(pile_x + 0.20,0,"+",fontsize=18,fontweight="bold",color="red",ha="center",va="center")
        ax.text(pile_x + pile_w - 0.20,0,"-",fontsize=18,fontweight="bold",color="blue",ha="center",va="center")
        for x in [1, 7]:
            ax.arrow(x, 2,0.45, 0,head_width=0.18,head_length=0.28,fc="green",ec="green",linewidth=2.5)
        for x in [ 3.5, 8.5]:
            ax.arrow(x, 0,-0.45, 0,head_width=0.18,head_length=0.28,fc="green",ec="green",linewidth=2.5)
        # --------------------------------------------------
        # Texte
        # --------------------------------------------------
        ax.text(1.5,2.3,"I₁",color="green",fontsize=14,fontweight="bold",ha="center")
        ax.text(7.5,2.3,"I₂",color="green",fontsize=14,fontweight="bold",ha="center")
        ax.text(3,-0.5,"I₃",color="green",fontsize=14,fontweight="bold",ha="center")
        ax.text(8,-0.5,"I₄",color="green",fontsize=14,fontweight="bold",ha="center")
        # --------------------------------------------------
        # Mise en forme
        # --------------------------------------------------
        ax.set_xlim(-0.5, 9.5)
        ax.set_ylim(-0.8, 2.9)
        ax.set_aspect("equal")
        ax.axis("off")
        fig.subplots_adjust(left=0.01,right=0.99,bottom=0.02,top=0.98)
        st.pyplot(fig)
        st.info("💡 Les trois ampèremètres indiquent la même valeur.")
        st.latex(r"I_1 = I_2 = I_3 = I_4 = 0,35\ A")
        st.success("✅ Dans un circuit en série, l'intensité électrique est la même en tous points.")
        st.subheader("6. Loi des nœuds")
        st.write("Un nœud est un point où arrivent au moins trois conducteurs.")
        fig, ax = plt.subplots(figsize=(10, 7))
        # ==================================================
        # FILS
        # ==================================================
        # Côté gauche
        ax.plot([0, 0], [0, 4], color="black", lw=3)
        # Haut gauche jusqu'à L1
        ax.plot([0, 2], [4, 4], color="black", lw=3)
        # Entre L1 et le nœud
        ax.plot([3, 5], [4, 4], color="black", lw=3)
        # Branche du haut
        ax.plot([5, 6], [4, 4], color="black", lw=3)
        ax.plot([7, 8], [4, 4], color="black", lw=3)
        ax.plot([9, 11], [4, 4], color="black", lw=3)
        # Branche du bas
        ax.plot([5, 6], [2, 2], color="black", lw=3)
        ax.plot([7, 8], [2, 2], color="black", lw=3)
        ax.plot([9, 11], [2, 2], color="black", lw=3)
        # Liaison verticale gauche des branches
        ax.plot([5, 5], [2, 4], color="black", lw=3)
        # Liaison verticale droite des branches
        ax.plot([11, 11], [2, 4], color="black", lw=3)
        # Retour vers la pile
        ax.plot([11, 11], [2, 0], color="black", lw=3)
        ax.plot([11, 8], [0, 0], color="black", lw=3)
        # Vers A1
        ax.plot([0, 2], [0, 0], color="black", lw=3)
        # De A1 à la pile
        ax.plot([3, 5], [0, 0], color="black", lw=3)
        # De la pile au retour
        ax.plot([7, 8], [0, 0], color="black", lw=3)
        # ==================================================
        # Ampèremetres
        # ==================================================
        a1 = Circle((2.5, 0),0.45,facecolor="#d0f0ff",edgecolor="black",linewidth=2)
        ax.add_patch(a1)
        ax.text(2.5,0,"I₁\n7.0 mA",ha="center",va="center",fontsize=9,fontweight="bold")
        a2 = Circle((6.5, 4), 0.5,facecolor="#d0f0ff",edgecolor="black",linewidth=2)
        ax.add_patch(a2)
        ax.text(6.5, 4,"I₂\n3,5 mA",ha="center",va="center",fontsize=9,fontweight="bold")
        a3 = Circle((6.5, 2), 0.5,facecolor="#d0f0ff",edgecolor="black",linewidth=2)
        ax.add_patch(a3)
        ax.text(6.5, 2,"I₁\n3,5 mA",ha="center",va="center",fontsize=9,fontweight="bold")
        # ==================================================
        # PILE
        # ==================================================
        pile = Rectangle((5, -0.5), 2, 1,facecolor="#eeeeee",edgecolor="black",linewidth=2)
        ax.add_patch(pile)
        ax.text(6,0,"Pile",ha="center",va="center",fontsize=11,fontweight="bold")
        ax.text(5.4, 0,"+",fontsize=18,fontweight="bold",color="red",ha="center",va="center")
        ax.text(6.6, 0,"-",fontsize=18,fontweight="bold",color="blue",ha="center",va="center")
        # ==================================================
        # Lampes
        # ==================================================
        l1 = Circle((2.5, 4), 0.5,facecolor="yellow",edgecolor="black",linewidth=2)
        ax.add_patch(l1)
        ax.text(2.5, 4, "L1",ha="center",va="center",fontsize=11,fontweight="bold")
        l2 = Circle((8.5, 4), 0.5,facecolor="yellow",edgecolor="black",linewidth=2)
        ax.add_patch(l2)
        ax.text(8.5, 4, "L2",ha="center",va="center",fontsize=11,fontweight="bold")
        l3 = Circle((8.5, 2), 0.5,facecolor="yellow",edgecolor="black",linewidth=2)
        ax.add_patch(l3)
        ax.text(8.5, 2, "L3",ha="center",va="center",fontsize=11,fontweight="bold")
        # ==================================================
        # FLÈCHES DU COURANT
        # ==================================================
        ax.arrow(2, 0, -0.8, 0,head_width=0.18,head_length=0.28,fc="green",ec="green",linewidth=2.5)
        ax.text(0.9, 0.5, "I₁",color="green",fontsize=18,fontweight="bold")
        ax.arrow(9.5, 4, 0.8, 0,head_width=0.18,head_length=0.28,fc="green",ec="green",linewidth=2.5)
        ax.text(10.1, 4.45, "I₂",color="green",fontsize=18,fontweight="bold")
        ax.arrow(9.5, 2, 0.8, 0,head_width=0.18,head_length=0.28,fc="green",ec="green",linewidth=2.5)
        ax.text(10.1, 2.45, "I₃",color="green",fontsize=18,fontweight="bold")
        # ==================================================
        # AFFICHAGE
        # ==================================================
        ax.set_xlim(-1, 12)
        ax.set_ylim(-1, 5)
        ax.set_aspect("equal")
        ax.axis("off")
        st.pyplot(fig)
        st.latex(r"I₁ = I₂ + I₃ ")
        st.success("✅ La somme des intensités des courants arrivant à un nœud est égale à la somme des intensités des courants partant de ce nœud.")

    if st.session_state.page == "cours":
        col1, col2 = st.columns([5, 1])
        with col1:
            st.write(" Si vous avez compris, cliquez sur le bouton : QCM 👉")
        with col2:
            if st.button("➡️ QCM", key="btn_qcm", use_container_width=True):
                st.session_state.page = "qcm"
                st.rerun()
    elif st.session_state.page == "qcm":
        st.header("✅ Vérification des connaissances")
        q1 = st.radio("Dans un métal, quels sont les porteurs de charge ?",
            ["Les cations", "Les électrons", "Les anions"],key="q1",index=None)
        q2 = st.radio("Dans une solution ionique, le courant est dû au déplacement :",
            ["Des électrons", "Des ions positifs et négatifs", "Des molécules"],key="q2",index=None)
        q3 = st.radio("Le courant conventionnel circule :",
            ["Du + vers le - du générateur", "Du - vers le + du générateur"],key="q3",index=None)

        q4 = st.radio("Quelle relation est correcte ?",
            ["Q = I × t", "Q = I / t", "I = Q × t"],key="q4",index=None)
        q5 = st.radio("Dans un circuit sans dérivation :",["La somme des intensités du courant est nulle",
                "La somme des intensités des courants entrant est égale à la somme des intensités des courants sortant",
                "L'intensité du courant est la même en tout point du circuit"],key="q5",index=None)
        q6 = st.radio("Dans un nœud :",["La somme des intensités du courant est nulle",
                "La somme des intensités des courants entrant est égale à la somme des intensités des courants sortant",
                "L'intensité du courant est la même en tout point du circuit"],key="q6",index=None)
        # =============================
        # Validation QCM
        # =============================
        if st.button("✅ Valider le QCM"):
            score = 0
            if q1 == "Les électrons":
                score += 1
            if q2 == "Des ions positifs et négatifs":
                score += 1
            if q3 == "Du + vers le - du générateur":
                score += 1
            if q4 == "Q = I × t":
                score += 1
            if q5 == "L'intensité du courant est la même en tout point du circuit":
                score += 1
            if q6 == "La somme des intensités des courants entrant est égale à la somme des intensités des courants sortant":
                score += 1
            st.session_state.score_qcm = score
            if score == 6:
                st.session_state.qcm_rate = False
            else:
                st.session_state.score_qcm = 0
                st.session_state.qcm_rate = True
        # =============================
        # QCM réussi
        # =============================
        if st.session_state.get("score_qcm", 0) == 6:
            col1, col2 = st.columns([5, 1])
            with col1:
                st.success("🎉 Félicitations ! QCM réussi : vous pouvez passer à la simulation")
            with col2:
                if st.button("🔬 Ouvrir la simulation", key="btn_qcm", use_container_width=True):
                    st.session_state.page = "simulation"
                    st.rerun()
        # =============================
        # QCM non réussi
        # =============================
        if st.session_state.get("qcm_rate", False):
            st.error("❌ Tu n'as pas obtenu 100 %. ""📘 Revois le cours puis réessaie le QCM.")
            if st.button("📘 Retour au cours"):
                st.session_state.page = "cours"
                st.session_state.qcm_rate = False
                st.rerun()
    # ==================================
    # PAGE SIMULATION
    # ==================================
    elif st.session_state.page == "simulation":
        # Sécurité d'accès
        if st.session_state.get("score_qcm", 0) != 6:
            st.error(
                "⛔ Accès refusé. Tu dois obtenir 6/6 au QCM avant d'accéder à la simulation.")
            if st.button("📘 Retour au cours"):
                st.session_state.page = "cours"
                st.rerun()
            st.stop()
        # st.header("🔬 Simulation : Lois des intensités")
        # ==================================
        # Initialisation
        # ==================================
        if "score_sens" not in st.session_state:
            st.session_state.score_sens = 0
        if "qcm_rate" not in st.session_state:
            st.session_state.qcm_rate = False
        if "erreurs_sens" not in st.session_state:
            st.session_state.erreurs_sens = []
        if "etape1_validee" not in st.session_state:
            st.session_state.etape1_validee = False
        if "etape1_validee" not in st.session_state:
            st.session_state.etape1_validee = False
        if "etape2_validee" not in st.session_state:
            st.session_state.etape2_validee = False
        if "etape3_validee" not in st.session_state:
            st.session_state.etape3_validee = False
        if "exercice_termine" not in st.session_state:
            st.session_state.exercice_termine = False
        if "simulation_terminee" not in st.session_state:
            st.session_state.simulation_terminee = False
        # ==================================
        # Initialisation sens courant
        # ==================================
        if "sens" not in st.session_state:
            st.session_state.sens = {
                "I1": random.choice(["droite", "gauche"]),
                "I2": random.choice(["droite", "gauche"]),
                "I3": random.choice(["droite", "gauche"]),
                "I4": random.choice(["haut", "bas"]),
                "I5": random.choice(["haut", "bas"]),
                "I6": random.choice(["haut", "bas"]),
                "I7": random.choice(["haut", "bas"]),
                "I8": random.choice(["droite", "gauche"])}

        # ==========================================
        # INITIALISATION DES COURANTS
        # ==========================================
        if "courants_generes" not in st.session_state:
            # Courant principal (I1 = I4 = I7)
            courant_principal = round(random.uniform(0.8, 1.8), 2)
            # Courant de branche (I3 = I5 = I6)
            courant_branche = round(random.uniform(0.1, courant_principal - 0.1), 2)
            I1 = courant_principal
            I4 = courant_principal
            I7 = courant_principal
            I3 = courant_branche
            I5 = courant_branche
            I6 = courant_branche
            I8 = courant_branche
            I2 = round(I1 - I3, 2)
            st.session_state.intensites = {"I1": I1,"I2": I2,"I3": I3,"I4": I4,"I5": I5,"I6": I6,"I7": I7,"I8": I8}
            # Couples autorisés pour garantir une solution unique
            paires_possibles = [("I1", "I3"),("I1", "I5"),("I1", "I6"),("I1", "I8"),("I4", "I3"),("I4", "I5"),
            ("I4", "I6"),("I4", "I8"),("I7", "I3"),("I7", "I5"),("I7", "I6"),("I7", "I8"),]
            st.session_state.courants_donnes = random.choice(paires_possibles)
            st.session_state.courants_generes = True
        # ==================================
        # Dessin lampe
        # ==================================
        def dessiner_lampe(ax, x, y, nom):
            lampe = plt.Circle((x, y),0.4,facecolor="yellow",edgecolor="black",linewidth=2)
            ax.add_patch(lampe)
            ax.text(x,y,nom,ha="center",va="center",fontsize=11,fontweight="bold")
        intensites = st.session_state.intensites
        I1 = intensites["I1"]
        I2 = intensites["I2"]
        I3 = intensites["I3"]
        I4 = intensites["I4"]
        I5 = intensites["I5"]
        I6 = intensites["I6"]
        I7 = intensites["I7"]
        I8 = intensites["I8"]
        courant1, courant2 = st.session_state.courants_donnes
        # ==================================
        # Dessin ampèremetre
        # ==================================
        def dessiner_amperemetre(ax, x, y, texte, nom):
            cercle = plt.Circle((x, y),0.5,facecolor="#d0f0ff",edgecolor="black",linewidth=2)
            ax.add_patch(cercle)
            ax.text(x, y,texte,ha="center",va="center",fontsize=8,fontweight="bold")
        # ==================================
        # Dessin pile
        # ==================================
        def dessiner_pile(ax, x, y):
            rect = plt.Rectangle((x - 0.8, y - 0.5),1.6, 1.0,fill=False,edgecolor="black",linewidth=2)
            ax.add_patch(rect)
            ax.text(x, y, "Pile",ha="center", va="center",fontsize=10, fontweight="bold")
            ax.text(x - 0.55, y, "+",ha="center", va="center",fontsize=14, fontweight="bold", color="red")
            ax.text(x + 0.55, y, "−",ha="center", va="center",fontsize=14, fontweight="bold", color="blue")
        # ==================================
        # Etiquettes
        # ==================================
        def etiquettes_intensites(ax):
            positions = {"I₃": (3.25, 4.5),"I₅": (-0.5, 2),"I₆": (8.5, 2),"I₂": (2.75, 2),"I₄": (-0.5, -0.5),"I₇": (8.5, -0.5),"I₁": (2.75, -1.5),"I₈": (5.6, 4.5)}
            for nom, (x, y) in positions.items():
                ax.text(x,y,nom,fontsize=14,color="red",fontweight="bold",ha="center",va="center")
        # ==================================
        # Schéma du circuit
        # ==================================
        def schema_circuit():
            fig, ax = plt.subplots(figsize=(10, 4))
            BON_SENS = {"I1": "gauche","I2": "droite","I3": "droite","I4": "haut","I5": "haut","I6": "bas","I7": "bas","I8": "droite"}
            # Étape 1 : afficher les choix de l'élève
            if st.session_state.etape == 1:
                sens_affiches = st.session_state.sens
            # Étapes suivantes : afficher le corrigé
            else:
                sens_affiches = BON_SENS
            # Haut horizontal
            ax.plot([0, 0.6], [4, 4], "k", lw=2)
            ax.plot([1.4, 1.7], [4, 4], "k", lw=2)
            ax.plot([2.7, 4.1], [4, 4], "k", lw=2)
            ax.plot([4.9, 6], [4, 4], "k", lw=2)
            ax.plot([7, 8], [4, 4], "k", lw=2)
            # Milieu horizontal
            ax.plot([0, 4.1], [1.5, 1.5], "k", lw=2)
            ax.plot([4.9, 6], [1.5, 1.5], "k", lw=2)
            ax.plot([7, 8], [1.5, 1.5], "k", lw=2)
            # Bas horizontal
            ax.plot([0, 1.1], [-1, -1], "k", lw=2)
            ax.plot([1.9, 3.7], [-1, -1], "k", lw=2)
            ax.plot([5.3, 6], [-1, -1], "k", lw=2)
            ax.plot([7, 8], [-1, -1], "k", lw=2)
            # Gauche vertical
            ax.plot([0, 0], [-1, 0.2], "k", lw=2)
            ax.plot([0, 0], [1.2, 2.5], "k", lw=2)
            ax.plot([0, 0], [3.5, 4], "k", lw=2)
            # Droit vertical
            ax.plot([8, 8], [-1, 0.2], "k", lw=2)
            ax.plot([8, 8], [1.2, 2.5], "k", lw=2)
            ax.plot([8, 8], [3.5, 4], "k", lw=2)
            # Ampèremètres verticaux toujours affichés
            def valeur_affichee(nom):
                # Étapes 1 et 2 : aucune valeur visible
                if st.session_state.etape < 3:
                    return "A"
                # Étape 3 : afficher uniquement les deux valeurs fournies
                if not st.session_state.get("etape3_validee", False):
                    if nom in [courant1, courant2]:
                        return f"A\n{intensites[nom]:.2f}"
                    return "A"
                # Après validation : afficher toutes les valeurs
                return f"A\n{intensites[nom]:.2f}"
            dessiner_amperemetre(ax, 2.2, 4, valeur_affichee("I3"), "I3")
            dessiner_amperemetre(ax, 6.5, 1.5, valeur_affichee("I2"), "I2")
            dessiner_amperemetre(ax, 6.5, -1, valeur_affichee("I1"), "I1")
            dessiner_amperemetre(ax, 0, 3, valeur_affichee("I5"), "I5")
            dessiner_amperemetre(ax, 0, 0.7, valeur_affichee("I4"), "I4")
            dessiner_amperemetre(ax, 8, 3, valeur_affichee("I6"), "I6")
            dessiner_amperemetre(ax, 8, 0.7, valeur_affichee("I7"), "I7")
            dessiner_amperemetre(ax, 6.5, 4, valeur_affichee("I8"), "I8")
            # Lampes
            dessiner_lampe(ax, 1, 4, "L4")
            dessiner_lampe(ax, 4.5, 4, "L3")
            dessiner_lampe(ax, 4.5, 1.5, "L2")
            dessiner_lampe(ax, 1.5, -1, "L1")
            # pile
            dessiner_pile(ax, 4.5, -1)
            # Intensités
            if st.session_state.etape <= 2:
                etiquettes_intensites(ax)
                # I1
                if sens_affiches["I1"] == "droite":
                    ax.arrow(2, -1, 0.5, 0,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(3.5, -1, -0.5, 0,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                # I2
                if sens_affiches["I2"] == "droite":
                    ax.arrow(2, 1.5, 0.5, 0,head_width=0.3, head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(3.5, 1.5, -0.5, 0,head_width=0.3, head_length=0.4,fc="blue", ec="blue")
                # I3
                if sens_affiches["I3"] == "droite":
                    ax.arrow(3, 4, 0.01, 0,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(3.5, 4, -0.01, 0,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                # I4
                if sens_affiches["I4"] == "haut":
                    ax.arrow(0, -0.3, 0, 0.01,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(0, 0, 0, -0.01,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                # I5
                if sens_affiches["I5"] == "haut":
                    ax.arrow(0, 2, 0, 0.01,head_width=0.3, head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(0, 2.1, 0, -0.01,head_width=0.3, head_length=0.4,fc="blue", ec="blue")
                # I6
                if sens_affiches["I6"] == "haut":
                    ax.arrow(8, 2, 0, 0.01,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(8, 2.1, 0, -0.01,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                # I7
                if sens_affiches["I7"] == "haut":
                    ax.arrow(8, -0.3, 0, 0.01,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(8, 0, 0, -0.05,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                # I8
                if sens_affiches["I8"] == "droite":
                    ax.arrow(5.3, 4, 0.01, 0,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
                else:
                    ax.arrow(5.8, 4, -0.01, 0,head_width=0.3,head_length=0.4,fc="blue", ec="blue")
            ax.set_xlim(-1, 9)
            ax.set_ylim(-1.6, 4.6)
            ax.axis("off")
            plt.tight_layout(pad=0)
            return fig
        # ==================================
        # GESTION DES ETAPES
        # ==================================
        if "etape" not in st.session_state:
            st.session_state.etape = 1
        if "score_sens" not in st.session_state:
            st.session_state.score_sens = 0
        if "score_relations" not in st.session_state:
            st.session_state.score_relations = 0
        if "score_calculs" not in st.session_state:
            st.session_state.score_calculs = 0
        # ==================================
        # ETAPE 1
        # ==================================
        if "etape1_validee" not in st.session_state:
            st.session_state.etape1_validee = False
        if "score_sens" not in st.session_state:
            st.session_state.score_sens = 0
        if "erreurs_sens" not in st.session_state:
            st.session_state.erreurs_sens = []
        if st.session_state.etape == 1:
            # ==================================
            # Boutons choix sens
            # ==================================
            st.subheader("🔄 Étape 1 : Observe le circuit et choisis le bon sens des courants")
            courants = ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8"]
            cols = st.columns(8)
            for i, courant in enumerate(courants):
                with cols[i]:
                    if st.button(f"↺ {courant}",disabled=st.session_state.etape1_validee):
                        sens = st.session_state.sens[courant]
                        if sens == "droite":
                            st.session_state.sens[courant] = "gauche"
                        elif sens == "gauche":
                            st.session_state.sens[courant] = "droite"
                        elif sens == "haut":
                            st.session_state.sens[courant] = "bas"
                        else:
                            st.session_state.sens[courant] = "haut"
                        st.rerun()
            # Affichage du schéma
            fig = schema_circuit()
            st.pyplot(fig, use_container_width=True)
            if not st.session_state.etape1_validee:
                if st.button("✅ Valider les sens", key="valider_sens"):
                    score_sens = 0
                    BON_SENS = {"I1": "gauche","I2": "droite","I3": "droite","I4": "haut","I5": "haut","I6": "bas","I7": "bas","I8": "droite"}
                    erreurs = []
                    for courant, sens_correct in BON_SENS.items():
                        if st.session_state.sens[courant] == sens_correct:
                            score_sens += 1
                        else:
                            erreurs.append(courant)
                    st.session_state.score_sens = score_sens
                    st.session_state.erreurs_sens = erreurs
                    st.session_state.etape1_validee = True
                    st.rerun()
            # ----------------------------
            # RESULTAT ETAPE 1
            # ----------------------------
            if st.session_state.etape1_validee:
                # Ligne 1 : score + erreurs
                col1, col2 = st.columns(2)
                with col1:
                    st.info(f"🎯 Score sens : "f"{st.session_state.score_sens}/8")
                with col2:
                    nb_erreurs = len(st.session_state.erreurs_sens)
                    if nb_erreurs == 0:
                        st.success("✅ 0 erreur")
                    else:
                        st.error(f"❌ {nb_erreurs} erreur(s)")
                # Ligne 2 : étape suivante + correction
                col_next, col_corr = st.columns([1, 3])
                with col_next:
                    if st.button("➡️ Étape suivante", key="vers_etape2"):
                        st.session_state.etape = 2
                        st.rerun()
                with col_corr:
                    with st.expander("✅ Voir la correction"):
                        c1, c2, c3, c4, c5, c6, c7,c8 = st.columns(8)
                        c1.write("I₁ : gauche")
                        c2.write("I₂ : droite")
                        c3.write("I₃ : droite")
                        c4.write("I₄ : haut")
                        c5.write("I₅ : haut")
                        c6.write("I₆ : bas")
                        c7.write("I₇ : bas")
                        c8.write("I₈ : droite")
        # ==================================
        # ETAPE 2
        # ==================================
        if "etape2_validee" not in st.session_state:
            st.session_state.etape2_validee = False
        if "score_relations" not in st.session_state:
            st.session_state.score_relations = 0
        if st.session_state.etape == 2:
            st.subheader("✏️ Étape 2 : Observe le circuit et trouve les relations entre les intensités")
            c1, c2, c3, c4, c5, c6 = st.columns(6)
            with c1:
                relation1 = st.text_input("I₁, I₂, I₃",key="relation1",disabled=st.session_state.etape2_validee)
            with c2:
                relation2 = st.text_input("I₂, I₄, I₅",key="relation2",disabled=st.session_state.etape2_validee)
            with c3:
                relation3 = st.text_input("I₂, I₆, I₇",key="relation3",disabled=st.session_state.etape2_validee)
            with c4:
                relation4 = st.text_input("I₁, I₄, I₇",key="relation4",disabled=st.session_state.etape2_validee)
            with c5:
                relation5 = st.text_input("I₃, I₅, I₆",key="relation5",disabled=st.session_state.etape2_validee)
            with c6:
                relation6 = st.text_input("I₃, I₆, I₈",key="relation6",disabled=st.session_state.etape2_validee)
            # ----------------------------------
            # APERÇU DES RÉPONSES
            # ----------------------------------
            with st.expander("🔍 Vérifier mes saisies avant validation"):
                st.write("Relation 1 :",relation1 if relation1 else "Aucune saisie")
                st.write("Relation 2 :",relation2 if relation2 else "Aucune saisie")
                st.write("Relation 3 :",relation3 if relation3 else "Aucune saisie")
                st.write("Relation 4 :",relation4 if relation4 else "Aucune saisie")
                st.write("Relation 5 :",relation5 if relation5 else "Aucune saisie")
                st.write("Relation 6 :",relation6 if relation6 else "Aucune saisie")
            # ----------------------------------
            # VALIDATION
            # ----------------------------------
            # Affichage du schéma
            fig = schema_circuit()
            st.pyplot(fig, use_container_width=True)
            if not st.session_state.etape2_validee:
                if st.button("✅ Valider les relations",key="valider_relations"):
                    score = 0
                    r1 = relation1.upper().replace(" ", "")
                    r2 = relation2.upper().replace(" ", "")
                    r3 = relation3.upper().replace(" ", "")
                    r4 = relation4.upper().replace(" ", "")
                    r5 = relation5.upper().replace(" ", "")
                    r6 = relation6.upper().replace(" ", "")
                    if r1 in ["I1=I2+I3","I1=I3+I2","I2+I3=I1","I3+I2=I1"]:
                        score += 1
                    if r2 in ["I4=I2+I5","I4=I5+I2","I2+I5=I4","I5+I2=I4"]:
                        score += 1
                    if r3 in ["I2+I6=I7","I6+I2=I7","I7=I2+I6","I7=I6+I2"]:
                        score += 1
                    if r4 in ["I1=I4=I7","I1=I7=I4","I4=I1=I7","I4=I7=I1","I7=I1=I4","I7=I4=I1"]:
                        score += 1
                    if r5 in ["I3=I5=I6","I3=I6=I5","I5=I3=I6","I5=I6=I3","I6=I3=I5","I6=I5=I3"]:
                        score += 1
                    if r6 in ["I3=I6=I8","I3=I8=I6","I6=I3=I8","I6=I8=I3","I8=I3=I6","I8=I6=I3"]:
                        score += 1
                    st.session_state.score_relations = score
                    st.session_state.etape2_validee = True
                    st.rerun()
        # ----------------------------------
        # RESULTATS ETAPE 2
        # ----------------------------------
        if st.session_state.etape == 2 and st.session_state.etape2_validee:
            # Ligne 1 : score + erreurs
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"🎯 Score relations : "f"{st.session_state.score_relations}/6")
            with col2:
                nb_erreurs = 6 - st.session_state.score_relations
                if nb_erreurs == 0:
                    st.success("✅ 0 erreur")
                else:
                    st.error(f"❌ {nb_erreurs} erreur(s)")
            # Ligne 2 : étape suivante + correction
            col_next, col_corr = st.columns([1, 3])
            with col_next:
                if st.button("➡️ Étape suivante", key="vers_etape3"):
                    st.session_state.etape = 3
                    st.rerun()
            with col_corr:
                with st.expander("✅ Voir la correction"):
                    c1, c2, c3, c4, c5, c6 = st.columns(6)
                    c1.write("**I1 = I2 + I3**")
                    c2.write("**I2 + I5 = I4**")
                    c3.write("**I2 + I6 = I7**")
                    c4.write("**I1 = I4 = I7**")
                    c5.write("**I3 = I5 = I6**")
                    c6.write("**I3 = I6 = I8**")
        # ==================================
        # ETAPE 3
        # ==================================
        if "etape3_validee" not in st.session_state:
            st.session_state.etape3_validee = False
        if "score_calculs" not in st.session_state:
            st.session_state.score_calculs = 0
        if "erreurs_calculs" not in st.session_state:
            st.session_state.erreurs_calculs = []
        if st.session_state.etape == 3:
            st.subheader("🧮 Étape 3 : Calcule les intensités manquantes")
            courant1, courant2 = st.session_state.courants_donnes
            courants_a_trouver = [c for c in ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8"] if c not in [courant1, courant2]]
            courants_a_trouver = [c for c in ["I1","I2","I3","I4","I5","I6","I7","I8"] if c not in [courant1, courant2]]
            # Affichage du schéma
            fig = schema_circuit()
            st.pyplot(fig, use_container_width=True)
            valeur1 = st.session_state.intensites[courant1]
            valeur2 = st.session_state.intensites[courant2]
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"📌 Courants donnés :")
            with col2:
                st.write(f"**{courant1} = {valeur1:.2f} A**")
            with col3:
                st.write(f"**{courant2} = {valeur2:.2f} A**")
            if "reponses_calculs" not in st.session_state:
                st.session_state.reponses_calculs = {}
            colonnes = st.columns(len(courants_a_trouver))
            for col, nom in zip(colonnes, courants_a_trouver):
                with col:
                    st.session_state.reponses_calculs[nom] = st.number_input(nom,min_value=0.0,step=0.01,format="%.2f",key=f"calc_{nom}")
            # ============================
            # Valeurs attendues
            # ============================
            I1 = st.session_state.intensites["I1"]
            I2 = st.session_state.intensites["I2"]
            I3 = st.session_state.intensites["I3"]
            I4 = st.session_state.intensites["I4"]
            I5 = st.session_state.intensites["I5"]
            I6 = st.session_state.intensites["I6"]
            I7 = st.session_state.intensites["I7"]
            I8 = st.session_state.intensites["I8"]
            # ============================
            # Validation
            # ============================
            if not st.session_state.etape3_validee:
                if st.button("✅ Vérifier les calculs", key="verifier_calculs"):
                    score_calculs = 0
                    erreurs = []
                    score_calculs = 0
                    erreurs = []
                    for nom in courants_a_trouver:
                        valeur = st.session_state.intensites[nom]
                        reponse = st.session_state.reponses_calculs.get(nom, 0)
                        if round(reponse, 2) == round(valeur, 2):
                            score_calculs += 1
                        else:
                            erreurs.append(nom)
                    st.session_state.score_calculs = score_calculs
                    st.session_state.erreurs_calculs = erreurs
                    st.session_state.etape3_validee = True
                    st.rerun()
            # ============================
            # Résultat Étape 3
            # ============================
            if st.session_state.etape3_validee:
                # Ligne 1 : score + erreurs
                col1, col2 = st.columns(2)
                with col1:
                    st.info(f"🎯 Score calculs : "f"{st.session_state.score_calculs}/{len(courants_a_trouver)}")
                with col2:
                    nb_erreurs = len(st.session_state.erreurs_calculs)
                    if nb_erreurs == 0:
                        st.success("✅ 0 erreur")
                    else:
                        st.error(f"❌ {nb_erreurs} erreur(s)")
                # Ligne 2 : étape suivante + correction
                col_next, col_corr = st.columns([1, 3])
                with col_next:
                    if st.button("➡️ Résultat final", key="vers_resultat_final"):
                        st.session_state.etape = 4
                        st.rerun()
                with col_corr:
                    with st.expander("✅ Voir la correction"):
                        c1, c2, c3, c4, c5, c6, c7, c8 = st.columns(8)
                        for nom in courants_a_trouver:
                            st.write(f"**{nom} = "f"{st.session_state.intensites[nom]:.2f} A**")
        # ==================================
        # RESULTAT FINAL
        # ==================================
        if st.session_state.etape == 4:
            score_sens = st.session_state.get("score_sens", 0)
            score_relations = st.session_state.get("score_relations", 0)
            score_calculs = st.session_state.get("score_calculs", 0)
            total = score_sens + score_relations + score_calculs
            total_max = 8 + 6 + 6
            Pourcentage = round(total * 100 / total_max, 1)
            col1, col2, col3 = st.columns(3)
            with col2:
                st.warning("🔒 Activité terminée.")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.success(f"✅ Score sens : {score_sens}/8")
            with col2:
                st.success(f"✅ Score relations : {score_relations}/6")
            with col3:
                st.success(f"✅ Score calculs : "f"{score_calculs}/6")
            col1, col2, col3 = st.columns(3)
            with col2:
                st.subheader("🏆 Résultat final")
            # ==================================
            # MESSAGE PEDAGOGIQUE
            # ==================================
            col1, col2 = st.columns(2)
            with col1:
                st.success(f"✅Score global : {Pourcentage}%")
            with col2:
                if Pourcentage >= 90:
                    st.success("🌟 Excellent travail !")
                    st.balloons()
                elif Pourcentage >= 75:
                    st.success("✅ Très bon travail.")
                elif Pourcentage >= 50:
                    st.warning("⚠️ Résultat satisfaisant.")
                else:
                    st.error("❌ Les lois des intensités ne sont pas encore acquises.")
            # ==================================
            # ENVOI DES RESULTATS
            # ==================================
            col1, col2, col3 = st.columns(3)
            with col1:
                nom_eleve = st.text_input("🧑 Nom et prénom de l'élève")
            with col3:
                if "resultat_envoye" not in st.session_state:
                    st.session_state.resultat_envoye = False
                if not st.session_state.resultat_envoye:
                    if st.button("📤 Envoyer mes résultats"):
                        if nom_eleve.strip() == "":
                            st.warning("⚠️ Saisissez votre nom et prénom.")
                        else:
                            enregistrer_resultat(nom_eleve,score_sens,score_relations,score_calculs,Pourcentage)
                            st.session_state.resultat_envoye = True
                            st.rerun()
                else:
                    st.success("✅ Résultats déjà envoyés au professeur.")
            # ==================================
            # NOUVEL EXERCICE
            # ==================================
            col1, col2, col3 = st.columns(3)
            with col2:
                if st.button("🔄 Nouvel exercice",key="nouvel_exercice"):
                    a_supprimer = [
                        # étapes
                        "etape","etape1_validee","etape2_validee","etape3_validee",
                        # simulation
                        "simulation_terminee","exercice_termine",
                        # envoi résultats
                        "resultat_envoye",
                        # courants
                        "sens",
                        # scores
                        "score_sens","score_relations","score_calculs",
                        # erreurs
                        "erreurs_sens","erreurs_calculs",
                        # données exercice
                        "courants_generes","courants_donnes","intensites",
                        "rep_I1","rep_I2","rep_I3","rep_I4","rep_I5","rep_I6","rep_I7","rep_I8",
                        # relations
                        "relation1","relation2","relation3","relation4",
                        # calculs
                        "calc_I1","calc_I2","calc_I3","calc_I4","calc_I5","calc_I6","calc_I7","calc_I8","reponses_calculs",]
                    for cle in a_supprimer:
                        if cle in st.session_state:
                            del st.session_state[cle]
                    st.session_state.page = "simulation"
                    st.rerun()
if __name__ == "__main__":
    afficher()