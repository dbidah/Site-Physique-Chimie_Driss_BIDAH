from tkinter import *
# ===================== Fenêtre =====================
window = Tk()
window.title("Associations de résistances")
window.geometry("1100x700")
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
canvas = Canvas(window, width=1000, height=450, bg="white")
canvas.grid(row=3, column=0, columnspan=10, pady=20)
# ===================== Résultat =====================
resultat = Label(window, text="", font=("Arial", 14), fg="red")
resultat.grid(row=2, column=0, columnspan=10)
# ===================== Variables =====================
mode_calcul = False
Req_global = 0
dernier_montage = None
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
    global mode_calcul, Req_global, dernier_montage
    mode_calcul = False
    Req_global = 0
    dernier_montage = None
    canvas.delete("all")
    resultat.config(text="")
    A.delete(0, END)
    B.delete(0, END)
    C.delete(0, END)
# ===================== BASE =====================
def base_lignes():
    fil(200,100,200,350)
    fil(800,100,800,350)
    fil(200,350,800,350)
# ===================== MONTAGES =====================
def R1_R2_R3():
    global Req_global, dernier_montage
    dernier_montage = R1_R2_R3
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(300,87,R1,"R1")
    R(460,87,R2,"R2")
    R(600,87,R3,"R3")

    fil(200,100,300,100)
    fil(380,100,460,100)
    fil(540,100,600,100)
    fil(680,100,800,100)

    O(500,350)
    Req_global = R1+R2+R3

def R1IIR2IIR3():
    global Req_global, dernier_montage
    dernier_montage = R1IIR2IIR3
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(460,87,R1,"R1")
    R(460,150,R2,"R2")
    R(460,215,R3,"R3")

    fil(200,100,460,100)
    fil(540,100,800,100)

    fil(200,165,460,165)
    fil(540,165,800,165)

    fil(200,230,460,230)
    fil(540,230,800,230)

    O(500,350)
    Req_global = 1/(1/R1+1/R2+1/R3)

def R1_R2IIR3():
    global Req_global, dernier_montage
    dernier_montage = R1_R2IIR3
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(350,87,R1,"R1")
    R(600,87,R2,"R2")
    R(600,200,R3,"R3")

    fil(200,100,350,100)
    fil(430,100,600,100)
    fil(680,100,800,100)
    fil(515,215,515,100)

    fil(515,215,600,215)
    fil(680,215,800,215)

    O(500,350)
    Req_global = R1 + 1/(1/R2+1/R3)

def R2_R1IIR3():
    global Req_global, dernier_montage
    dernier_montage = R2_R1IIR3
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(350,87,R2,"R2")
    R(600,87,R1,"R1")
    R(600,200,R3,"R3")

    fil(200,100,350,100)
    fil(430,100,600,100)
    fil(680,100,800,100)
    fil(515,215,515,100)

    fil(515,215,600,215)
    fil(680,215,800,215)

    O(500,350)
    Req_global = R2 + 1/(1/R1+1/R3)

def R3_R1IIR2():
    global Req_global, dernier_montage
    dernier_montage = R3_R1IIR2
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(350,87,R3,"R3")
    R(600,87,R2,"R2")
    R(600,200,R1,"R1")

    fil(200,100,350,100)
    fil(430,100,600,100)
    fil(680,100,800,100)
    fil(515,215,515,100)

    fil(515,215,600,215)
    fil(680,215,800,215)

    O(500,350)
    Req_global = R3 + 1/(1/R1+1/R2)

def R1IIR2_R3():
    global Req_global, dernier_montage
    dernier_montage = R1IIR2_R3
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(300,87,R3,"R3")
    R(600,87,R2,"R2")
    R(460,215,R1,"R1")

    fil(200,100,300,100)
    fil(380,100,600,100)
    fil(680,100,800,100)

    fil(200,230,460,230)
    fil(540,230,800,230)

    O(500,350)
    Req_global = 1/(1/R1 + 1/(R2+R3))

def R2IIR1_R3():
    global Req_global, dernier_montage
    dernier_montage = R2IIR1_R3
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(300,87,R1,"R1")
    R(600,87,R3,"R3")
    R(460,215,R2,"R2")

    fil(200,100,300,100)
    fil(380,100,600,100)
    fil(680,100,800,100)

    fil(200,230,460,230)
    fil(540,230,800,230)

    O(500,350)
    Req_global = 1/(1/R2 + 1/(R1+R3))

def R3IIR1_R2():
    global Req_global, dernier_montage
    dernier_montage = R3IIR1_R2
    canvas.delete("all")
    base_lignes()
    R1,R2,R3=get_values()

    R(300,87,R1,"R1")
    R(600,87,R2,"R2")
    R(460,215,R3,"R3")

    fil(200,100,300,100)
    fil(380,100,600,100)
    fil(680,100,800,100)

    fil(200,230,460,230)
    fil(540,230,800,230)

    O(500,350)
    Req_global = 1/(1/R3 + 1/(R1+R2))
# ===================== CALCUL =====================
def calculer():
    if dernier_montage:
        dernier_montage()
        x,y = pos_ohm
        canvas.create_text(x,y+15,text=str(round(Req_global,2)),
                           font=("Arial",12,"bold"))
# ===================== BOUTONS =====================
Button(window,text="Série",bg="blue",fg="white",command=R1_R2_R3).grid(row=1,column=0)
Button(window,text="Parallèle",bg="red",fg="white",command=R1IIR2IIR3).grid(row=1,column=1)

Button(window,text="R1_(R2//R3)",command=R1_R2IIR3).grid(row=1,column=2)
Button(window,text="R2_(R1//R3)",command=R2_R1IIR3).grid(row=1,column=3)
Button(window,text="R3_(R1//R2)",command=R3_R1IIR2).grid(row=1,column=4)

Button(window,text="R1//(R2_R3)",command=R1IIR2_R3).grid(row=1,column=5)
Button(window,text="R2_(R1//R3)",command=R2IIR1_R3).grid(row=1,column=6)
Button(window,text="R3//(R1_R2)",command=R3IIR1_R2).grid(row=1,column=7)

Button(window,text="Calculer Req",bg="black",fg="white",command=calculer).grid(row=5,column=4)
Button(window,text="RESET",bg="orange",command=reset_affichage).grid(row=5,column=5)
# ===================== Lancement =====================
window.mainloop()
