import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import re
import time
import webbrowser

MP, MN, ME, E = 1.673e-27, 1.675e-27, 9.109e-31, 1.602e-19
ESPECES = [('H','H',1,1,0),('H⁺','H',1,1,1),('C','C',6,12,0),('N','N',7,14,0),('N³⁻','N',7,14,-3),('O','O',8,16,0),('O²⁻','O',8,16,-2),('Cl','Cl',17,35,0)]
COLS = [('Espèce','Protons','Nucléons','Neutrons','Électrons'),('Espèce','Protons (kg)','Neutrons (kg)','Électrons (kg)','Total (kg)'),('Espèce','Protons (C)','Neutrons (C)','Électrons (C)','Total (C)')]
QUESTIONS = [
 ('Le nombre d électrons est égal à :',('Z − c','A − Z','A + Z','A − Z'),0),
 ('La masse de l atome est concentrée dans :',('ses protons et ses neutrons','ses protons et ses électrons','ses électrons et ses neutrons'),0),
 ('Un atome est électriquement neutre car :',('il a autant de protons que de neutrons','il a autant de d électrons que de neutrons','il a autant de protons que d électrons'),2)]
RAPPELS = ['', 'Masses : proton = 1,673 × 10⁻²⁷ kg ; neutron = 1,675 × 10⁻²⁷ kg ; électron = 9,109 × 10⁻³¹ kg', 'Charges : proton = +1,602 × 10⁻¹⁹ C ; neutron = 0 C ; électron = −1,602 × 10⁻¹⁹ C']

root=tk.Tk()
root.title('TP : atomes et ions - trois tableaux')
root.geometry('1370x940')
root.minsize(1020,690)
root.columnconfigure(0,weight=1)
root.rowconfigure(2,weight=1)
DATA={}
selection=[None]
valides=set()
score=[0]
canvas_symboles=[]

# Couleurs usuelles de maquettes moleculaires : H blanc, C noir, N bleu, O rouge, Cl vert.
COULEURS={'H':('#FFFFFF','#202020'),'C':('#303030','#FFFFFF'),'N':('#2766C8','#FFFFFF'),'O':('#DC3333','#FFFFFF'),'Cl':('#35A653','#101010')}

def bouton(parent,texte,commande,couleur='#2463A4',etat='normal'):
    return tk.Button(parent,text=texte,command=commande,bg=couleur,fg='white',activebackground=couleur,activeforeground='white',disabledforeground='#666666',font=('Arial',10,'bold'),relief='raised',bd=2,state=etat,padx=10,pady=5)

def notation(c):
    return '' if c==0 else (str(abs(c)) if abs(c)!=1 else '')+('+' if c>0 else '−')

def choisir(i):
    selection[0]=i
    nom,element,z,a,c=ESPECES[i]
    cv=canvas_symboles[i]
    fond, texte = COULEURS[element]
    cv.config(bg=fond)
    cv.delete('all')
    cv.create_text(65,43,text=element,font=('Arial',26,'bold'),fill=COULEURS[element][1])
    cv.create_text(35,26,text=str(a),font=('Arial',11,'bold'),fill=COULEURS[element][1])
    cv.create_text(35,58,text=str(z),font=('Arial',11,'bold'),fill=COULEURS[element][1])
    if c: cv.create_text(99,25,text=notation(c),font=('Arial',12,'bold'),fill=COULEURS[element][1])
    if len(DATA)<len(ESPECES):
        for entry in champs.values(): entry.delete(0,'end')
        if i in DATA:
            for k,v in zip(('Z','A','c'),DATA[i]): champs[k].insert(0,str(v))
        statut.config(text=f'{nom} : lis Z, A et c sur le symbole et calcule les particules.')

haut=ttk.LabelFrame(root,text='Atomes et ions : clique sur le bouton H de la ligne en dessous pour afficher son symbole. Saisie les valeurs de : Z , A et de la charge c et clique sur Calculer les particules. Répète cette opérations pour tous les atomes puis répond au QCM')
haut.grid(row=0,column=0,sticky='ew',padx=10,pady=5)
for i,(nom,element,_,_,_) in enumerate(ESPECES):
    haut.columnconfigure(i,weight=1)
    fond,texte=COULEURS[element]
    b=tk.Button(
        haut,
        text=nom,
        bg='#E8E8E8',
        fg='black',
        activebackground='#D0D0D0',
        activeforeground='black',
        font=('Arial',12,'bold'),
        command=lambda j=i:choisir(j),
        relief='raised',
        bd=3
    )
    b.grid(row=0,column=i,sticky='ew',padx=4,pady=(6,2))
    cv=tk.Canvas(
        haut,
        width=130,
        height=77,
        bg='#F0F0F0',
        highlightthickness=1,
        highlightbackground='#8c9baa'
    )
    cv.grid(row=1,column=i,sticky='ew',padx=4,pady=(0,5))
    canvas_symboles.append(cv)

saisie=ttk.Frame(root)
saisie.grid(row=1,column=0,sticky='ew',padx=12,pady=5)
champs={}
for j,k in enumerate(('Z','A','c')):
    ttk.Label(saisie,text=k+' :').grid(row=0,column=j*2,padx=(12,3))
    champs[k]=ttk.Entry(saisie,width=8)
    champs[k].grid(row=0,column=j*2+1)
compteur=ttk.Label(saisie,text='Saisie : 0/8')
compteur.grid(row=0,column=7,padx=22)

btn_calcul_particules = bouton(
    saisie,
    'Nombre de particules',
    lambda: calculer(0),
    '#087D63'
)

btn_calcul_particules.grid(
    row=0,
    column=12,
    padx=20
)

conteneur=ttk.Frame(root)
conteneur.grid(row=2,column=0,sticky='nsew',padx=10)
conteneur.columnconfigure(0,weight=1)
conteneur.rowconfigure(0,weight=1)
zone=tk.Canvas(conteneur,highlightthickness=0)
scroll=ttk.Scrollbar(conteneur,orient='vertical',command=zone.yview)
zone.configure(yscrollcommand=scroll.set)
zone.grid(row=0,column=0,sticky='nsew')
scroll.grid(row=0,column=1,sticky='ns')
interieur=ttk.Frame(zone)
fenetre=zone.create_window((0,0),window=interieur,anchor='nw')
interieur.bind('<Configure>',lambda ev:zone.configure(scrollregion=zone.bbox('all')))
zone.bind('<Configure>',lambda ev:zone.itemconfigure(fenetre,width=ev.width))

tables=[]; calculs=[]; validations=[]; passages=[]; radios=[]; vars_qcm=[]; messages=[]

def valeurs(i,t):
    z,a,c=DATA[i]; p=z; n=a-z; el=z-c; nom=ESPECES[i][0]
    if t==0: return (nom,p,a,n,el)
    if t==1: return (nom,f'{p*MP:.3e}',f'{n*MN:.3e}',f'{el*ME:.3e}',f'{p*MP+n*MN+el*ME:.3e}')
    return (nom,f'{p*E:+.3e}','0',f'{-el*E:+.3e}',f'{c*E:+.3e}')

def remplir(t):
    tree=tables[t]
    tree.delete(*tree.get_children())
    for i in range(len(ESPECES)):
        if i in DATA: tree.insert('','end',values=valeurs(i,t))
    if len(DATA)==len(ESPECES):
        calculs[t].config(state='disabled')
        validations[t].config(state='normal')
        for r in radios[t]: r.config(state='normal')
        messages[t].config(text='Observe le tableau puis réponds au QCM.')

def calculer(t):
    if t==0:
        i=selection[0]
        if i is None:
            messagebox.showwarning('Sélection','Choisis un atome ou un ion en haut.')
            return
        try: z,a,c=(int(champs[k].get().strip()) for k in ('Z','A','c'))
        except ValueError:
            messagebox.showwarning('Saisie','Saisis des entiers pour Z, A et c. Pour un atome neutre, c = 0.')
            return
        if z<=0 or a<z or z-c<0 or (z,a,c)!=ESPECES[i][2:]:
            messagebox.showwarning('Vérification','Relis les valeurs Z, A et c sur le symbole.')
            return
        DATA[i]=(z,a,c)
        remplir(0)
        compteur.config(text=f'Saisie : {len(DATA)}/8')
        statut.config(text=f'{ESPECES[i][0]} enregistré. Les données seront réutilisées dans les tableaux 2 et 3.')
        if len(DATA)==len(ESPECES):
            for entry in champs.values(): entry.config(state='disabled')
    else:
        if t-1 not in valides: return
        remplir(t)
        statut.config(text=f'Tableau {t+1} rempli à partir des valeurs saisies au tableau 1.')

def valider(t):
    if t in valides or len(tables[t].get_children())!=len(ESPECES): return
    rep=vars_qcm[t].get()
    if rep<0:
        messages[t].config(text='Coche une réponse.')
        return
    valides.add(t)
    if rep==QUESTIONS[t][2]:
        score[0]+=10/3
        messages[t].config(text='Bonne réponse !')
    else: messages[t].config(text='Réponse incorrecte. Bonne réponse : '+QUESTIONS[t][1][QUESTIONS[t][2]])
    validations[t].config(state='disabled')
    for r in radios[t]: r.config(state='disabled')
    passages[t].config(state='normal')

# Transmission du score selon le principe utilise dans calcul_Req.py.
# La page HTML doit etre dans le meme dossier que ce programme.
FICHIER_RESULTAT = "resultat_TP_atome_score.html"

def chemin_resultat():
    return Path(__file__).resolve().parent / FICHIER_RESULTAT

def effacer_ancien_score():
    fichier = chemin_resultat()
    if not fichier.is_file():
        return
    try:
        contenu = fichier.read_text(encoding="utf-8-sig")
        contenu = re.sub(
            r'(<meta\s+name="score-python"\s+content=")[^"]*(")',
            lambda m: m.group(1) + m.group(2), contenu, count=1)
        contenu = re.sub(
            r'(<meta\s+name="date-score-python"\s+content=")[^"]*(")',
            lambda m: m.group(1) + m.group(2), contenu, count=1)
        fichier.write_text(contenu, encoding="utf-8")
    except OSError as erreur:
        messagebox.showwarning("Score precedent", str(erreur))

def ouvrir_resultat_final():
    if len(valides) != 3:
        messagebox.showwarning("TP incomplet", "Valide les trois QCM avant de consulter le bilan.")
        return
    fichier = chemin_resultat()
    if not fichier.is_file():
        messagebox.showerror("Fichier introuvable", f"Place {FICHIER_RESULTAT} dans le meme dossier que atome.py.")
        return
    try:
        contenu = fichier.read_text(encoding="utf-8-sig")
        motif = r'(<meta\s+name="score-python"\s+content=")[^"]*(")'
        if not re.search(motif, contenu):
            messagebox.showerror("Balise manquante", "La page HTML doit contenir : <meta name=\"score-python\" content=\"\">")
            return
        contenu = re.sub(motif, lambda m: m.group(1) + f"{score[0]:g}" + m.group(2), contenu, count=1)
        date = str(int(time.time()*1000))
        motif_date = r'(<meta\s+name="date-score-python"\s+content=")[^"]*(")'
        if re.search(motif_date, contenu):
            contenu = re.sub(motif_date, lambda m: m.group(1) + date + m.group(2), contenu, count=1)
        else:
            contenu = contenu.replace('<meta name="score-python"',
                f'<meta name="date-score-python" content="{date}">\n<meta name="score-python"', 1)
        fichier.write_text(contenu, encoding="utf-8")
    except OSError as erreur:
        messagebox.showerror("Erreur d'ecriture", str(erreur))
        return
    webbrowser.open(fichier.as_uri())

def suivant(t):
    if t not in valides: return
    passages[t].config(state='disabled')
    if t<2:
        calculs[t+1].config(state='normal')
        messages[t+1].config(text='Tu peux maintenant calculer ce tableau.')
        statut.config(text=f'Tableau {t+2} déverrouillé.')
    else:
        messagebox.showinfo('Bilan final',f'Score QCM : {score[0]:.2f}/10')
        btn_resultat.config(state='normal')

for t,titre in enumerate(('Nombre de particules','Masses des particules','Charges électriques')):
    ligne=ttk.Frame(interieur)
    ligne.pack(fill='x',padx=5,pady=6)
    ligne.columnconfigure(0,weight=3)
    ligne.columnconfigure(1,weight=2)

    gauche=ttk.LabelFrame(ligne,text=f'Tableau {t+1} : {titre}')
    gauche.grid(row=0,column=0,sticky='nsew',padx=(0,8))

    ligne_superieure = ttk.Frame(gauche)
    ligne_superieure.pack(fill='x', padx=8, pady=5)

    ligne_superieure.columnconfigure(0, weight=1)
    ligne_superieure.columnconfigure(1, weight=0)

    if t == 0:
        calculs.append(btn_calcul_particules)

    else:
        cadre_bouton = ttk.Frame(gauche)
        cadre_bouton.pack(fill='x', pady=(0,5))


        b = bouton(
            cadre_bouton,
            ('Calcul de masses',
            'Calcul de charges')[t-1],
            lambda k=t: calculer(k),
            '#087D63',
            'disabled'
        )

        b.pack(anchor='center')

        calculs.append(b)

    if RAPPELS[t]:
        ttk.Label(
            gauche,
            text=RAPPELS[t],
            wraplength=700
        ).pack(anchor='w', padx=8, pady=(0,5))

    tree=ttk.Treeview(gauche,columns=COLS[t],show='headings',height=8)
    for j,col in enumerate(COLS[t]):
        tree.heading(col,text=col)
        tree.column(col,width=105 if j==0 else 145,minwidth=85,anchor='center')
    tree.pack(fill='x',padx=8,pady=(0,7))
    tables.append(tree)
    droite=ttk.LabelFrame(ligne,text=f'QCM {t+1}')
    droite.grid(row=0,column=1,sticky='nsew')
    ttk.Label(droite,text=QUESTIONS[t][0],wraplength=360,font=('Arial',10,'bold')).pack(anchor='w',padx=9,pady=6)
    v=tk.IntVar(value=-1); vars_qcm.append(v)
    groupe=[]
    for j,option in enumerate(QUESTIONS[t][1]):
        r=ttk.Radiobutton(droite,text=option,variable=v,value=j,state='disabled')
        r.pack(anchor='w',padx=10,pady=3)
        groupe.append(r)
    radios.append(groupe)
    bv=bouton(droite,'Valider le QCM',lambda k=t:valider(k),'#2763B0','disabled')
    bv.pack(anchor='w',padx=10,pady=5)
    validations.append(bv)
    bs=bouton(droite,'Tableau suivant' if t<2 else 'Afficher le bilan',lambda k=t:suivant(k),'#B66A19','disabled')
    bs.pack(anchor='w',padx=10,pady=5)
    passages.append(bs)
    m=ttk.Label(droite,text='Complète le tableau pour répondre.',wraplength=360)
    m.pack(anchor='w',padx=10,pady=4)
    messages.append(m)

statut=ttk.Label(root,text='Clique sur un atome ou un ion en haut pour afficher son symbole.')
cadre_info = ttk.Frame(gauche)
cadre_info.pack(fill='x', padx=5, pady=5)

cadre_info.columnconfigure(0, weight=1)
cadre_info.columnconfigure(1, weight=0)

message_fin = ttk.Label(
    cadre_info,
    text="H enregistré. Les données seront réutilisées dans les tableaux 2 et 3."
)
message_fin.grid(row=0, column=0, sticky="w")

btn_resultat = bouton(
    cadre_info,
    "Résultat final",
    ouvrir_resultat_final,
    "#2463A4",
    "disabled"
)

btn_resultat.grid(row=0, column=0, padx=(20, 0))
effacer_ancien_score()
root.mainloop()
