import streamlit as st

st.set_page_config(page_title="TP Résistances", page_icon="⚡")

st.title("⚡ TP : Résistances en série et en parallèle")

# Initialisation
if "tentatives" not in st.session_state:
    st.session_state.tentatives = 0

if "score" not in st.session_state:
    st.session_state.score = None

if "valide" not in st.session_state:
    st.session_state.valide = False

# ==========================
# Choix du montage
# ==========================

montage = st.radio(
    "Choisir le type de montage",
    ["Série", "Parallèle"]
)

st.subheader("Données")

R1 = st.number_input("R1 (Ω)", value=100.0)
R2 = st.number_input("R2 (Ω)", value=220.0)
R3 = st.number_input("R3 (Ω)", value=330.0)

st.divider()

# ==========================
# FORMULE ATTENDUE
# ==========================

if montage == "Série":
    formule_attendue = "R1+R2+R3"

else:
    formule_attendue = "1/(1/R1+1/R2+1/R3)"

st.subheader("✍️ Question")

st.write("Compléter l'instruction Python :")

if montage == "Série":
    st.code("Req = ?", language="python")
else:
    st.code("Req = ?", language="python")

reponse = st.text_input(
    "Votre formule Python (sans écrire 'Req =')"
)

# ==========================
# VERIFICATION
# ==========================

if not st.session_state.valide:

    if st.button("✅ Vérifier la formule"):

        reponse_nettoyee = reponse.replace(" ", "")

        if reponse_nettoyee == formule_attendue:

            st.session_state.valide = True

            if st.session_state.tentatives == 0:
                st.session_state.score = 3

            elif st.session_state.tentatives == 1:
                st.session_state.score = 2

            else:
                st.session_state.score = 1

            st.success(
                f"Bonne réponse ! Score = {st.session_state.score}/3"
            )

        else:

            st.session_state.tentatives += 1

            reste = 3 - st.session_state.tentatives

            if reste > 0:

                st.error(
                    f"Réponse incorrecte. Il reste {reste} tentative(s)."
                )

            else:

                st.session_state.score = 0
                st.session_state.valide = True

                st.error("Aucune tentative restante.")

                st.info(
                    f"Formule correcte : Req = {formule_attendue}"
                )

                st.warning("Score obtenu : 0/3")

# ==========================
# PARTIE CALCUL
# ==========================

if st.session_state.valide:

    st.divider()

    st.subheader("🧮 Calcul de la résistance équivalente")

    st.write(f"Score formule Python : **{st.session_state.score}/3**")

    if st.button("Calculer Req"):

        if montage == "Série":

            Req = R1 + R2 + R3

        else:

            Req = 1 / (
                1/R1 +
                1/R2 +
                1/R3
            )

        st.success(f"Req = {Req:.2f} Ω")

        st.subheader("📝 À reporter dans votre document réponse")

        st.write(f"- Type de montage : {montage}")
        st.write(f"- Valeur de Req : {Req:.2f} Ω")
        st.write(
            f"- Score formule Python : {st.session_state.score}/3"
        )

# ==========================
# NOUVEL ESSAI
# ==========================

st.divider()

if st.button("🔄 Recommencer"):

    st.session_state.tentatives = 0
    st.session_state.score = None
    st.session_state.valide = False

    st.rerun()
