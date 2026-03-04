import tkinter as tk
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D


# --------------- FONCTION PRINCIPALE ------------------------
def recup_calcul():
	try:
		L1 = float(val_L1.get())
		L2 = float(val_L2.get())
		L3 = float(val_L3.get())
		L4 = float(val_L4.get())
		dx = float(val_dx.get())
		TetaInt = float(val_tetaint.get())
		TetaExt = float(val_tetaext.get())
	except ValueError:
		res.config(text="Entrer uniquement des valeurs numériques", fg="red")
		return

	# VERIFICATIONS
	if dx <= 0 or L1 <= 0 or L2 <= 0 or L3 <= 0 or L4 <= 0:
		res.config(text="Toutes les valeurs doivent être positives", fg="red")
		return

	if L3 >= L1 or L4 >= L2:
		res.config(text="Condition requise : L3 < L1 et L4 < L2", fg="red")
		return

	# DISCRÉTISATION
	m = int(L1 / dx) + 1
	n = int(L2 / dx) + 1

	m1 = int((L1 - L3) / (2 * dx))
	n1 = int((L2 - L4) / (2 * dx))
	m2 = m1 + int(L3 / dx)
	n2 = n1 + int(L4 / dx)


	#INITIALISATION DE LA TEMPERATURE DU FOUR
	tableau = [[TetaInt for i in range(m)] for j in range (n)]


	#INITIALISATION DE LA TEMPERATURE DE LA PAROI EXTERNE
	for i in range (0,n):
		tableau[i][0] = TetaExt
		tableau[i][m - 1] = TetaExt
	for j in range (0, m):
		tableau[0][j] = TetaExt
		tableau[n - 1][j] = TetaExt


	#INITIALISATION DE LA TEMPERATURE DU PAROI INTERNE
	for i in range (n1,n2 + 1):
		tableau[i][m1] = TetaInt
		tableau[i][m2] = TetaInt
	for j in range (m1,m2 + 1):
		tableau[n1][j] = TetaInt
		tableau[n2][j] = TetaInt


	#CALCUL DES TEMPERATURE ENTRE LES DEUX PAROIS DU FOUR EN UTILISANT LA METHODE DE GAUSS SEIDEL
	for k in range(1,1000):
		t = tableau.copy()
		for i in range(1,n - 1):
			for j in range(1, m -1):
				if not(n1 <= i <= n2 and m1 <= j <= m2):
					tableau[i][j] = round(1/4*(t[i-1][j] + t[i+1][j] + t[i][j-1] + t[i][j+1]),2)

	#AFFICHAGE DU TABLEAU
	for ligne in tableau:
		print(ligne)

# -------------------------- GRAPHIQUES (FICHIERS PNG) ------------------------------------
	T = np.array(tableau)
	x = np.linspace(0, L1, m)
	y = np.linspace(0, L2, n)
	X, Y = np.meshgrid(x, y)

	# --- Graphe 3D ---
	fig = plt.figure(figsize=(8, 6))
	ax = fig.add_subplot(111, projection="3d")
	ax.plot_surface(X, Y, T, cmap="magma")
	ax.set_title("Distribution 3D de la température")
	ax.set_xlabel("X")
	ax.set_ylabel("Y")
	ax.set_zlabel("Température (°C)")
	plt.savefig("temperature_3D.png", dpi=200)
	plt.close(fig)

	# --- Isothermes ---
	plt.figure(figsize=(8, 6))
	plt.contourf(X, Y, T, levels=15, cmap="magma")
	plt.colorbar(label="Température (°C)")
	plt.title("Lignes isothermes")
	plt.xlabel("X")
	plt.ylabel("Y")
	plt.savefig("isothermes.png", dpi=200)
	plt.close()

	res.config(
		text="Graphes générés : temperature_3D.png et isothermes.png",
		fg="green"
	)


# -------------------------------- INTERFACE TKINTER -----------------------------
fenetre = tk.Tk()
fenetre.title("Étude de la distribution de température dans un four")
fenetre.geometry("650x720")
fenetre.resizable(False, False)

tk.Label(
	fenetre,
	text="Étude de la distribution de température dans les parois du four",
	bg='#f3c62c',
	fg="#308dc4",
	font="Cambria 13 bold",
	width=400,
	height=3
).pack(side="top")

def champ(label):
	tk.Label(fenetre, text=label, font="Arial 11").pack(pady=10)
	e = tk.Entry(fenetre, width=20, justify="center")
	e.pack(pady=2)
	return e

val_L1 = champ("\nEntrer L1")
val_L2 = champ("Entrer L2")
val_L3 = champ("Entrer L3")
val_L4 = champ("Entrer L4")
val_dx = champ("Entrer le pas dx")
val_tetaint = champ("Température intérieure")
val_tetaext = champ("Température extérieure")

bouton = tk.Button(
	fenetre,
	text="GÉNÉRER LES GRAPHES",
	font="Cambria 10",
	bg="#021222",
	fg="white",
	command=recup_calcul
)
bouton.pack(pady=15)

res = tk.Label(fenetre, font="Arial 12 italic")
res.pack()

tk.Label(
	fenetre,
	text="Développé par Finaritra Nambinina\n© Février 2025",
	bg="#021222",
	fg="white",
	width=100,
	height=3
).pack(side="bottom")

fenetre.mainloop()
