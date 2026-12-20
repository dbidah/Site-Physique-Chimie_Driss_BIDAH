from tkinter import *
from tkinter import ttk
from tkinter import messagebox
# ===================== Fenêtre =====================
window = Tk()
window.title("Associations de résistances")
window.geometry("1150x800")

# ===================== Entrées =====================
Label(window, text="R1 (Ω)").grid(row=0, column=0)
A = Entry(window)
A.grid(row=0, column=1)

Label(window, text="R2 (Ω)").grid(row=0, column=2)
B = Entry(window)
B.grid(row=0, column=3)

Label(window, text="R3 (Ω)").grid(row=0, column=4)
C = Entry(window)
C.grid(row=0, column=5)
# ===================== Canvas =====================
canvas = Canvas(window, width=800, height=380, bg="white")
canvas.grid(row=3, column=0, columnspan=10, pady=20)

montage_actuel = 0
montage_valide = 0
score = 0
montages_notes = set()
qcm_valides = set()

points_montages = {
    1: 1,
    2: 1,
    3: 1,
    4: 1,
    5: 1.5,
    6: 1.5,
    7: 1.5,
    8: 1.5
}

# ===================== Résultat =====================
resultat = Label(window, text="", font=("Arial", 14), fg="red")
resultat.grid(row=2, column=0, columnspan=10)
# ===================== TABLEAU =====================
colonnes = ("Montage", "R1", "R2", "R3", "Req")

tableau = ttk.Treeview(
    window,
    columns=("Montage", "R1", "R2", "R3", "Req"),
    show="headings",
    height=8
)

tableau.heading("Montage", text="Montage")
tableau.heading("R1", text="R1")
tableau.heading("R2", text="R2")
tableau.heading("R3", text="R3")
tableau.heading("Req", text="Req")

tableau.column("Montage", width=220, anchor="center")
tableau.column("R1", width=80, anchor="center")
tableau.column("R2", width=80, anchor="center")
tableau.column("R3", width=80, anchor="center")
tableau.column("Req", width=100, anchor="center")

tableau.grid(row=4, column=0, columnspan=10, pady=10)
# ===================== CONSIGNES =====================

cadre_consignes = LabelFrame(
    window,
    text="Consignes de travail",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)

cadre_consignes.grid(
    row=3,
    column=10,
    padx=20,
    pady=10,
    sticky="n"
)

texte_consignes = (
    "1. Saisir les valeurs de R1, R2 et R3.\n\n"
    "2. Cliquer sur Série pour commencer.\n\n"
    "3. Observer le montage électrique.\n\n"
    "4. Cliquer sur Mesurer Req.\n\n"
    "5. Modifier les résistances et effectuer 4 mesures.\n\n"
    "6. Examiner les résultats du tableau.\n\n"
    "7. Cocher la bonne réponse au QCM.\n\n"
    "8. Cliquer sur Valider.\n\n"
    "9. Passer au montage suivant."
)

Label(
    cadre_consignes,
    text=texte_consignes,
    font=("Arial", 10),
    justify="left",
    anchor="w"
).pack()

# ===================== QCM =====================
cadre_qcm = LabelFrame(
    window,
    text="Questionnaire",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)

cadre_qcm.grid(row=4, column=10, rowspan=3, padx=20, sticky="n")

Label(
    cadre_qcm,
    text="Cochez la bonne réponse :",
    font=("Arial", 11, "bold")
).pack(anchor="w")

reponse = IntVar()
bonne_reponse = 1
nom_montage = ""
nb_mesures = 0
# ===================== Choix du QCM =====================
RadioButton1 = Radiobutton(
    cadre_qcm,
    text="Req = R1 + R2 + R3",
    variable=reponse,
    value=1
)
RadioButton1.pack(anchor="w")

RadioButton2 = Radiobutton(
    cadre_qcm,
    text="Req = 1/(1/R1 + 1/R2 + 1/R3)",
    variable=reponse,
    value=2
)
RadioButton2.pack(anchor="w")

RadioButton3 = Radiobutton(
    cadre_qcm,
    text="Req = (R1 × R2 × R3)/(R1 + R2 + R3)",
    variable=reponse,
    value=3
)
RadioButton3.pack(anchor="w")
# ===================== Variables =====================
bonne_reponse = 1
nom_montage = ""

# Bouton sélectionné
bouton_actif = None
# ===================== CODE COULEUR =====================
couleurs = {0:"black",1:"brown",2:"red",3:"orange",4:"yellow",
            5:"green",6:"blue",7:"violet",8:"grey",9:"white"}

def code_couleur(val):
    val = int(val)
    val_str = str(val)

    if val < 10:
        d1, d2, mult = 0, val, 0
    elif val < 100:
        d1, d2 = int(val_str[0]), int(val_str[1])
        mult = 0
    else:
        d1, d2 = int(val_str[0]), int(val_str[1])
        mult = len(val_str) - 2

    return couleurs[d1], couleurs[d2], couleurs[mult], "gold"
# ===================== Outils =====================
def get_values():
    return float(A.get()), float(B.get()), float(C.get())

def R(x, y, valeur, nom):
    # rectangle
    canvas.create_rectangle(x, y, x+80, y+30, fill="beige")

    # code couleur (inchangé)
    try:
        c1, c2, c3, c4 = code_couleur(valeur)
        canvas.create_rectangle(x+10,y,x+15,y+30,fill=c1)
        canvas.create_rectangle(x+25,y,x+30,y+30,fill=c2)
        canvas.create_rectangle(x+40,y,x+45,y+30,fill=c3)
        canvas.create_rectangle(x+55,y,x+60,y+30,fill=c4)
    except:
        pass

    # ✅ Nom au-dessus
    canvas.create_text(x+40, y-10, text=nom, font=("Arial", 12, "bold"))


def O(x, y):
    global pos_ohm
    pos_ohm = (x, y)
    r = 40
    canvas.create_oval(x-r,y-r,x+r,y+r,fill="lightyellow")
    canvas.create_text(x,y-10,text="Ω",font=("Arial",18,"bold"))

def fil(x1,y1,x2,y2):
    canvas.create_line(x1,y1,x2,y2,width=2)
# ===================== RESET =====================
def reset_affichage():
    global nb_mesures

    # Remettre le compteur à zéro
    nb_mesures = 0

    # Réactiver le bouton Mesurer Req
    btn_mesurer.config(state="normal")
    btn_valider.config(state="disabled")
    btn_reset.config(state="normal")

    # Vider le tableau des mesures
    for ligne in tableau.get_children():
        tableau.delete(ligne)

    # Effacer le résultat
    resultat.config(text="")

def selectionner_bouton(btn):
    global bouton_actif

    # Réinitialiser les mesures
    reset_affichage()

    # Remettre l'ancien bouton à sa couleur normale
    if bouton_actif:
        bouton_actif.config(
            bg="SystemButtonFace",
            fg="black"
        )

    # Mettre le nouveau bouton en rouge
    btn.config(
        bg="red",
        fg="white"
    )

    bouton_actif = btn
# ===================== BASE =====================
def base_lignes():
    fil(100,310,100,60) # fil vertical gauche
    fil(700,60,700,310) # fil vertical droite
    fil(100,310,700,310) # fil horizontal ohmmètre
    fil(100,60,700,60) # fil horizontal du haut
# ===================== MONTAGES =====================
def R1_R2_R3():
    global montage_actuel
    montage_actuel = 1
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")

    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R1 + R2 + R3"

    dernier_montage = R1_R2_R3

    canvas.delete("all")
    base_lignes()


    R1,R2,R3 = get_values()

    R(200,45,R1,"R1")
    R(360,45,R2,"R2")
    R(500,45,R3,"R3")

    O(400,310)
    Req_global = R1 + R2 + R3
    # QCM
    RadioButton1.config(text="Req est supérieure à la plus grande résistance")
    RadioButton2.config(text="Req est inférieure à la plus petite résistance")
    RadioButton3.config(text="Req est entre la grande et la petite résistance")
    bonne_reponse = 1

def R1IIR2IIR3():
    global montage_actuel
    montage_actuel = 2
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R1 // R2 // R3"
    dernier_montage = R1IIR2IIR3
    canvas.delete("all")
    base_lignes()
    fil(100,135,700,135) # fil horizontal R2
    fil(100,215,700,215) # fil horizontal R3

    R1,R2,R3=get_values()

    R(360,45,R1,"R1")
    R(360,120,R2,"R2")
    R(360,200,R3,"R3")

    O(400,310)
    Req_global = 1/(1/R1+1/R2+1/R3)
    # QCM
    RadioButton1.config(text="Req est supérieure à la plus grande résistance")
    RadioButton2.config(text="Req est inférieure à la plus petite résistance")
    RadioButton3.config(text="Req est entre la grande et la petite résistance")

    global bonne_reponse
    bonne_reponse = 2

def R1_R2IIR3():
    global montage_actuel
    montage_actuel = 3
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R1_(R2 // R3)"
    dernier_montage = R1_R2IIR3
    canvas.delete("all")
    base_lignes()
    fil(400,165,700,165) # fil horizontal du milieu
    fil(400,60,400,165) # fil vertical du milieu
    R1,R2,R3=get_values()

    R(200,45,R1,"R1")
    R(500,150,R3,"R3")
    R(500,45,R2,"R2")

    O(400,310)
    Req_global = R1 + 1/(1/R2+1/R3)
    # QCM
    RadioButton1.config(text="On calcule d'abord l'association parallèle R2 // R3")
    RadioButton2.config(text="On calcule d'abord l'association série R1_R2")
    RadioButton3.config(text="Req est supérieure à la plus grande résistance")

    global bonne_reponse
    bonne_reponse = 1

def R2_R1IIR3():
    global montage_actuel
    montage_actuel = 4
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R2_(R1 // R3)"
    dernier_montage = R2_R1IIR3
    canvas.delete("all")
    base_lignes()
    fil(400,165,700,165) # fil horizontal du milieu
    fil(400,60,400,165) # fil vertical du milieu
    R1,R2,R3=get_values()

    R(200,45,R2,"R2")
    R(500,150,R3,"R3")
    R(500,45,R1,"R1")

    O(400,310)
    Req_global = R2 + 1/(1/R1+1/R3)
    # QCM
    RadioButton1.config(text="On calcule d'abord l'association parallèle R1 // R3")
    RadioButton2.config(text="On calcule d'abord l'association série R1_R2")
    RadioButton3.config(text="Req est supérieure à la plus grande résistance")

    global bonne_reponse
    bonne_reponse = 1

def R3_R1IIR2():
    global montage_actuel
    montage_actuel = 5
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R3 + (R1 // R2)"
    dernier_montage = R3_R1IIR2
    canvas.delete("all")
    base_lignes()
    fil(400,165,700,165) # fil horizontal du milieu
    fil(400,60,400,165) # fil vertical du milieu
    R1,R2,R3=get_values()

    R(200,45,R3,"R3")
    R(500,150,R2,"R2")
    R(500,45,R1,"R1")

    O(400,310)
    Req_global = R3 + 1/(1/R1+1/R2)
    # QCM
    RadioButton1.config(text="On calcule d'abord l'association R1_R2")
    RadioButton2.config(text="Req est inférieure à la plus petite résistance")
    RadioButton3.config(text="On calcule d'abord l'association parallèle R1 // R2")

    global bonne_reponse
    bonne_reponse = 3

def R1IIR2_R3():
    global montage_actuel
    montage_actuel = 6
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R1 // (R2 + R3)"
    dernier_montage = R1IIR2_R3
    canvas.delete("all")
    base_lignes()
    fil(100,165,700,165) # fil horizontal du milieu
    R1,R2,R3=get_values()

    R(200,45,R3,"R3")
    R(360,150,R1,"R1")
    R(500,45,R2,"R2")

    O(400,310)
    Req_global = 1/(1/R1 + 1/(R2+R3))
    # QCM
    RadioButton1.config(text="On calcule d'abord l'association parallèle entre R1 et R2")
    RadioButton2.config(text="Req est inférieure à la plus petite résistance")
    RadioButton3.config(text="On calcule d'abord l'association série entre R2 et R3")

    global bonne_reponse
    bonne_reponse = 3

def R2IIR1_R3():
    global montage_actuel
    montage_actuel = 7
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R2 // (R1 + R3)"
    dernier_montage = R2IIR1_R3
    canvas.delete("all")
    base_lignes()
    fil(100,165,700,165) # fil horizontal du milieu
    R1,R2,R3=get_values()

    R(200,45,R3,"R3")
    R(360,150,R2,"R2")
    R(500,45,R1,"R1")


    O(400,310)
    Req_global = 1/(1/R2 + 1/(R1+R3))
    # QCM
    RadioButton1.config(text="On calcule d'abord l'association parallèle entre R1 et R2")
    RadioButton2.config(text="On calcule d'abord l'association série entre R1 et R3")
    RadioButton3.config(text="On calcule d'abord l'association parallèle entre R2 et R3")

    global bonne_reponse
    bonne_reponse = 2

def R3IIR1_R2():
    global montage_actuel
    montage_actuel = 8
    message_qcm.config(text="")
    reponse.set(0)
    RadioButton1.config(state="normal")
    RadioButton2.config(state="normal")
    RadioButton3.config(state="normal")
    global Req_global, dernier_montage, bonne_reponse, nom_montage
    nom_montage = "R3 // (R1 + R2)"
    dernier_montage = R3IIR1_R2
    canvas.delete("all")
    base_lignes()
    fil(100,165,700,165) # fil horizontal du milieu
    R1,R2,R3=get_values()

    R(200,45,R2,"R2")
    R(360,150,R3,"R3")
    R(500,45,R1,"R1")


    O(400,310)
    Req_global = 1/(1/R3 + 1/(R1+R2))
    # QCM
    RadioButton1.config(text="On calcule d'abord l'association série entre R1 et R2")
    RadioButton2.config(text="On calcule d'abord l'association parallèle entre R1 et R3")
    RadioButton3.config(text="Req est supérieure à la plus grande résistance")

    global bonne_reponse
    bonne_reponse = 1
# ===================== CALCUL =====================
def calculer():

    global nb_mesures

    if nb_mesures >= 4:
        messagebox.showinfo(
            "Limite atteinte",
            "Vous avez utilisé vos 4 mesures."
        )
        return

    nb_mesures += 1
    message_qcm.config(
        text=f"Mesure {nb_mesures}/4",
        fg="blue"
    )
    if nb_mesures == 4:
        btn_mesurer.config(state="disabled")
        btn_reset.config(state="disabled")
        btn_valider.config(state="normal")

    # reste de la fonction calculer
    global Req_global

    if dernier_montage:

        dernier_montage()

        x, y = pos_ohm

        Req = round(Req_global, 2)

        canvas.create_text(
            x,
            y+15,
            text=f"{Req} Ω",
            font=("Arial",12,"bold")
        )

        # récupération des valeurs saisies
        R1 = A.get()
        R2 = B.get()
        R3 = C.get()

        # ajout d'une ligne dans le tableau
        MAX_MONTAGES = 8

        if len(tableau.get_children()) >= MAX_MONTAGES:
            tableau.delete(tableau.get_children()[0])
        tableau.insert(
            "",
            "end",
            values=(nom_montage, R1, R2, R3, Req)
        )
# ===================== Validation =====================
message_qcm = Label(
    cadre_qcm,
    text="",
    fg="blue",
    font=("Arial", 11, "bold")
)

message_qcm.pack(pady=10)

def verifier_qcm():
    global score, montage_valide

    # Vérifier si le QCM a déjà été validé
    if montage_actuel in qcm_valides:
        return

    # Vérifier si une réponse a été cochée
    if reponse.get() == 0:
        message_qcm.config(
            text="Veuillez cocher une réponse.",
            fg="red"
        )
        return

    # Bloquer toute nouvelle tentative
    qcm_valides.add(montage_actuel)

    # Vérifier la réponse
    if reponse.get() == bonne_reponse:

        score += points_montages[montage_actuel]

        message_qcm.config(
            text="✅ Bonne réponse !",
            fg="green"
        )

    else:
        message_qcm.config(
            text="❌ Mauvaise réponse.",
            fg="red"
        )

    # Désactiver les choix du QCM
    RadioButton1.config(state="disabled")
    RadioButton2.config(state="disabled")
    RadioButton3.config(state="disabled")

    montage_valide = montage_actuel

    # Activation du montage suivant
    boutons = [
        btn_serie,
        btn_parallele,
        btn_R1_R2IIR3,
        btn_R2_R1IIR3,
        btn_R3_R1IIR2,
        btn_R1IIR2_R3,
        btn_R2IIR1_R3,
        btn_R3IIR1_R2
    ]

    boutons[montage_actuel - 1].config(state="disabled")

    if montage_actuel < 8:
        boutons[montage_actuel].config(state="normal")

    else:
        afficher_score()
        btn_resultat.config(state="normal")

def afficher_score():
    messagebox.showinfo(
        "Bilan du TP",
        f"Votre score : {score:g} / 10"
    )

def afficher_score():
    if score >= 8:
        appreciation = "Excellent !"
    elif score >= 6:
        appreciation = "Bon travail !"
    elif score >= 5:
        appreciation = "Travail satisfaisant."
    else:
        appreciation = "Des révisions sont nécessaires."

    messagebox.showinfo(
        "Bilan du TP",
        f"Votre score : {score:g} / 10\n\n"
        f"Appréciation : {appreciation}"
    )

def effacer_ancien_score():
    from pathlib import Path
    import re

    fichier = Path(__file__).resolve().parent / "resultat_TP_score.html"

    if fichier.exists():
        contenu = fichier.read_text(encoding="utf-8")

        contenu = re.sub(
            r'(<meta name="score-python" content=")[^"]*(")',
            r'\g<1>\g<2>',
            contenu
        )

        fichier.write_text(contenu, encoding="utf-8")

def ouvrir_resultat_final():
    import webbrowser
    from pathlib import Path
    import re

    fichier_html = Path(__file__).resolve().parent / "resultat_TP_Req_score.html"
    if not fichier_html.is_file():
        messagebox.showerror("Erreur", "Le fichier resultat_TP_Req_score.html est introuvable.")
        return

    try:
        contenu = fichier_html.read_text(encoding="utf-8-sig")
        motif = r'(<meta\s+name="score-python"\s+content=")[^"]*(")'
        if not re.search(motif, contenu):
            messagebox.showerror("Erreur", "La page resultat_TP_score.html doit être remplacée par la version fournie.")
            return
        contenu = re.sub(
            motif,
            lambda m: m.group(1) + f"{score:g}" + m.group(2),
            contenu,
            count=1
        )

        # Enregistrer la date du nouveau score Python
        import time

        date_score = int(time.time() * 1000)

        motif_date = r'<meta name="date-score-python" content="[^"]*">'

        nouvelle_date = (
            f'<meta name="date-score-python" content="{date_score}">'
        )

        if re.search(motif_date, contenu):
            contenu = re.sub(motif_date, nouvelle_date, contenu)
        else:
            contenu = contenu.replace(
                '<meta name="score-python"',
                nouvelle_date + '\n<meta name="score-python"',
                1
            )

        # Sauvegarde systématique du fichier
        fichier_html.write_text(contenu, encoding="utf-8")
    except OSError as erreur:
        messagebox.showerror("Erreur d'écriture", str(erreur))
        return

    webbrowser.open(fichier_html.as_uri())

# ===================== BOUTONS =====================
btn_serie = Button(
    window,
    text="Série",
    command=lambda:[selectionner_bouton(btn_serie),R1_R2_R3()]
)
btn_serie.grid(row=1,column=0)

btn_parallele = Button(
    window,
    text="Parallèle",
    command=lambda:[selectionner_bouton(btn_parallele),R1IIR2IIR3()]
)
btn_parallele.grid(row=1,column=1)

btn_R1_R2IIR3 = Button(
    window,
    text="R1_(R2//R3)",
    command=lambda:[selectionner_bouton(btn_R1_R2IIR3),R1_R2IIR3()]
)
btn_R1_R2IIR3.grid(row=1,column=2)

btn_R2_R1IIR3 = Button(
    window,
    text="R2_(R1//R3)",
    command=lambda:[selectionner_bouton(btn_R2_R1IIR3),R2_R1IIR3()]
)
btn_R2_R1IIR3.grid(row=1,column=3)

btn_R3_R1IIR2 = Button(
    window,
    text="R3_(R1//R2)",
    command=lambda:[selectionner_bouton(btn_R3_R1IIR2),R3_R1IIR2()]
)
btn_R3_R1IIR2.grid(row=1,column=4)

btn_R1IIR2_R3 = Button(
    window,
    text="R1//(R2_R3)",
    command=lambda:[selectionner_bouton(btn_R1IIR2_R3),R1IIR2_R3()]
)
btn_R1IIR2_R3.grid(row=1,column=5)

btn_R2IIR1_R3 = Button(
    window,
    text="R2//(R1_R3)",
    command=lambda:[selectionner_bouton(btn_R2IIR1_R3),R2IIR1_R3()]
)
btn_R2IIR1_R3.grid(row=1,column=6)

btn_R3IIR1_R2 = Button(
    window,
    text="R3//(R1_R2)",
    command=lambda:[selectionner_bouton(btn_R3IIR1_R2),R3IIR1_R2()]
)
btn_R3IIR1_R2.grid(row=1,column=7)
btn_R3IIR1_R2.grid(row=1,column=7)
# Activation progressive des montages
btn_parallele.config(state="disabled")
btn_R1_R2IIR3.config(state="disabled")
btn_R2_R1IIR3.config(state="disabled")
btn_R3_R1IIR2.config(state="disabled")
btn_R1IIR2_R3.config(state="disabled")
btn_R2IIR1_R3.config(state="disabled")
btn_R3IIR1_R2.config(state="disabled")

btn_mesurer = Button(
    window,
    text="Mesurer Req",
    bg="black",
    fg="white",
    command=calculer
)

btn_mesurer.grid(row=3, column=2, sticky="s", pady=5)

btn_reset = Button(
    window,
    text="RESET",
    bg="orange",
    command=reset_affichage
)

btn_reset.grid(row=3, column=6, sticky="s", pady=5)


btn_valider = Button(
    cadre_qcm,
    text="Valider",
    bg="green",
    fg="white",
    command=verifier_qcm,
    state="disabled"
)

btn_valider.pack(pady=10)
btn_resultat = Button(
    window,
    text="Voir mon résultat final",
    bg="blue",
    fg="white",
    font=("Arial", 12, "bold"),
    command=ouvrir_resultat_final,
    state="disabled"
)

btn_resultat.grid(
    row=5,
    column=0,
    columnspan=10,
    pady=15
)
# ===================== Lancement =====================
effacer_ancien_score()

window.mainloop()
