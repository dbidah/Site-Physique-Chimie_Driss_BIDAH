from tkinter import *
from tkinter.font import Font as f
import math
import tkinter.messagebox
def Quitter():
    exit = tkinter.messagebox.askyesno("voulez-vous vraiment quitter","Confirm if you want to exit")
    if exit >0:
        window.destroy()
        return
def nouveau():
    B.delete(0, END)
    C.delete(0, END)
    D.delete(0, END)
    chaine1.configure(text="")
    chaine2.configure(text="")
    chaine3.configure(text="")
    chaine4.configure(text="")
    chaine5.configure(text="")
    chaine6.configure(text="")
    chaine7.configure(text="")
    chaine8.configure(text="")
    chaine9.configure(text="")
def reset():
    tkinter.messagebox.showinfo("voulez-vous vraiment effacer", "effacer")
    B.delete(0, END)
    C.delete(0, END)
    D.delete(0, END)
    chaine1.configure(text="")
    chaine2.configure(text="")
    chaine3.configure(text="")
    chaine4.configure(text="")
    chaine5.configure(text="")
    chaine6.configure(text="")
    chaine7.configure(text="")
    chaine8.configure(text="")
    chaine9.configure(text="")

# ==========================================================================================================================================================
def calcul1():
    A = int(B.get())
    Z = int(C.get())
    c = int(D.get())
# ================================================================Calcul du nombre de protons================================================================

    protons = Z

    chaine1.configure(text=protons,fg = 'green')
# ================================================================Calcul du nombre de neutrons==============================================================

    neutrons = A - Z

    chaine2.configure(text=neutrons,fg = 'green')
# ================================================================Calcul du nombre d'électrons================================================================

    electrons = Z - c

    chaine3.configure(text=electrons,fg = 'green')


# ================================================================Masses des particules en kg================================================================
mp = 1.6726e-27         #masse du proton  en kg
mn = 1.6749e-27         #masse du meutron en kg
me = 9.1e-31            #charge de l'électron en kg
def calcul2():

    A = int(B.get())
    Z = int(C.get())
    c = int(D.get())
# ================================================================Calcul de la masse du noyau================================================================

    mnoyau = Z*mp+(A-Z)*mn

    chaine4.configure(text=f"{mnoyau:.6e}",fg = 'blue')

# ================================================================Calcul de la masse de l'atome================================================================

    matome = Z*mp+(A-Z)*mn+(Z)*me

    chaine5.configure(text=f"{matome:.6e}",fg = 'blue')

# ================================================================Calcul de la masse de l'ion================================================================

    mion = Z*mp+(A-Z)*mn+(Z-c)*me

    chaine6.configure(text=f"{mion:.6e}",fg = 'blue')

# ================================================================Charges des particules en C================================================================
e = 1.6e-19         #charge élémentaire en Coulomb
cp = e              #charge du proton en fonction de e
cn = 0              #charge du neutron en fonction de e
ce = -e             #charge de l'électron en fonction de e

def calcul3():
    A = int(B.get())
    Z = int(C.get())
    c = int(D.get())
# ================================================================Calcul de la charge du noyau================================================================

    cnoyau = Z*cp+(A-Z)*cn

    chaine7.configure(text=("+",int(round(cnoyau/cp,0)),"e"),fg = 'red')

# ================================================================Calcul de la charge de l'atome================================================================

    catome = Z*cp+(A-Z)*cn+(Z)*ce

    chaine8.configure(text=(int(catome/cp),"e"),fg = 'red')


# ================================================================Calcul de la charge de l'ion================================================================

    cion = Z*cp+(A-Z)*cn+(Z-c)*ce

    chaine9.configure(text=(int(round(cion/cp,0)),"e"),fg = 'red')
#========================================================================fenêtres=============================================================================
window = Tk()
window.title("Constitution et masse d'un atome ")
window.geometry("1200x1000")
window.config(background="#4065A4")
#====================================================================Les titres================================================================================
label_title = Label(window,padx=10, text="Nombre de protons", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='green')
label_title.grid(row=4, column=0)
label_title = Label(window,padx=10, text="Nombre de neutrons", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='green')
label_title.grid(row=4, column=1)
label_title = Label(window,padx=10, text="Nombre délectrons", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='green')
label_title.grid(row=4, column=5)
label_title = Label(window,padx=10, text="Masse du noyau", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='blue')
label_title.grid(row=8, column=0)
label_title = Label(window,padx=10, text="Masse de l'atome", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='blue')
label_title.grid(row=8, column=1)
label_title = Label(window,padx=10, text="Masse de l'ion", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='blue')
label_title.grid(row=8, column=5)
label_title = Label(window,padx=10, text="Charge noyau", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='red')
label_title.grid(row=11, column=0)
label_title = Label(window,padx=10, text="Charge de l'atome", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='red')
label_title.grid(row=11, column=1)
label_title = Label(window,padx=10, text="Charge de l'ion", font=("Helvetica", 16), bd=7, bg='#FFFFFF', fg='red')
label_title.grid(row=11, column=5)
label_title = Label(window,padx=18,text="X",font=('Helvetica', 70),fg='Black').grid(row=1, column=3)
A = Label(window,padx=10,text=" Entrer le nombre de masse A",font=('Helvetica', 16), bd=7).grid(row=0, column=1)
n = Label(window,text=" Entrer la charge de l'atome  ",font=('Helvetica', 16), bd=7).grid(row=0, column=5)
Z = Label(window,text=" Entrer le numéro atomique Z    ",font=('Helvetica', 16), bd=7).grid(row=2, column=1)

#======================================================================bouttons=================================================================================
Button(window,padx=10,text="Constitution",font=('Helvetica', 16),fg='green', bd=7,relief=RIDGE, command=calcul1).grid(row=3, column=3)
Button(window,padx=10,text="Masses en kg",font=('Helvetica', 16),fg='blue', bd=7,relief=RIDGE, command=calcul2).grid(row=7, column=3)
Button(window,padx=10,text="Charges en C",font=('Helvetica', 16),fg='red', bd=7,relief=RIDGE, command=calcul3).grid(row=10, column=3)
Button(window,padx=18,text="Quitter",font=('Helvetica', 16),fg='red', bg='#000000', bd=7,relief=RIDGE, command=Quitter).grid(row=13, column=0)
button = Button(window,padx=18,text="Reset",font=('Helvetica', 16),fg='green', bg='#000000', bd=7,relief=RIDGE,command=reset).grid(row=13, column=5)
#=================================================================Entrée des données============================================================================
B = Entry(window,font=('Helvetica', 16), bd=7,width=3)
C = Entry(window,font=('Helvetica', 16), bd=7,width=3)
D = Entry(window,font=('Helvetica', 16), bd=7,width=3)
chaine1 = Label(window,font=('Helvetica', 16),fg='blue', bd=9,width=5)
chaine2 = Label(window,font=('Helvetica', 16),fg='red', bd=9,width=5)
chaine3 = Label(window,font=('Helvetica', 16),fg='green', bd=9,width=5)
chaine4 = Label(window,font=('Helvetica', 16),fg='blue', bd=9,width=20)
chaine5 = Label(window,font=('Helvetica', 16),fg='red', bd=9,width=20)
chaine6 = Label(window,font=('Helvetica', 16),fg='green', bd=9,width=20)
chaine7 = Label(window,font=('Helvetica', 16),fg='blue', bd=9,width=20)
chaine8 = Label(window,font=('Helvetica', 16),fg='red', bd=9,width=20)
chaine9 = Label(window,font=('Helvetica', 16),fg='green', bd=9,width=20)
#================================================================Affichage des résultats========================================================================
B.grid(row=0, column=2,pady=15)
C.grid(row=2, column=2,pady=15)
D.grid(row=0, column=4,pady=15)
chaine1.grid(row=6, column=0,pady=10)
chaine2.grid(row=6, column=1,pady=10)
chaine3.grid(row=6, column=5,pady=10)
chaine4.grid(row=9, column=0,pady=10)
chaine5.grid(row=9, column=1,pady=10)
chaine6.grid(row=9, column=5,pady=10)
chaine7.grid(row=12, column=0,pady=10)
chaine8.grid(row=12, column=1,pady=10)
chaine9.grid(row=12, column=5,pady=10)
#==============================================================Création d'une barre de menu======================================================================
menu_bar = Menu(window)
file_menu = Menu(menu_bar,tearoff=0)
file_menu.add_command(label="Nouveau", command = nouveau)
file_menu.add_command(label="Quitter", command = window.destroy)
menu_bar.add_cascade(label="Fichier",menu = file_menu)
window.config(menu=menu_bar)
window.mainloop()
window.mainloop()
