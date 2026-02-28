import tkinter as tk
from datetime import datetime

fenetre = tk.Tk()
fenetre.title("Montre numérique")
fenetre.geometry("350x150")
fenetre.configure(bg="black")

#Conteneur central
fram_centre = tk.Frame(fenetre, bg="black")
fram_centre.pack(expand=True)

label_heure = tk.Label(
    fram_centre,
    font=("Arial",30,"bold"),
    bg="black",
    fg="cyan"
)
label_heure.pack()

label_date = tk.Label(
    fram_centre,
    font=("Arial",14),
    bg="black",
    fg="white"
)
label_date.pack()

def mettre_a_jour():
    maintenant = datetime.now()
    label_heure.config(text=maintenant.strftime("%H:%M:%S"))
    label_date.config(text=maintenant.strftime("%d/%m/%Y"))
    fenetre.after(1000,mettre_a_jour)

mettre_a_jour()
fenetre.mainloop()