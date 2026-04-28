import csv
import matplotlib.pyplot as plt
import os

# Gets the directory where analyse.py is located
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "ventes.csv")

# Now open using the full path
# data = pd.read_csv(file_path)
# --- 1. CONFIGURATION ---
fichier_entree = 'ventes.csv'
fichier_sortie = 'resultats_final.csv'

# Initialisation des variables
ca_total = 0
meilleur_ca = 0
meilleur_produit_id = ""
lignes_calculees = []

print("--- Initialisation de l'analyse ---")

# --- 2. TRAITEMENT DES DONNÉES (Questions 2 à 6) ---
try:
    with open(fichier_entree, mode='r', encoding='utf-8') as fichier:
        lecteur = csv.DictReader(fichier)

        for ligne in lecteur:
            # Conversion des types
            id_p = ligne['ID']
            prix = float(ligne['Prix'])
            quantite = int(ligne['Quantite'])
            remise = float(ligne['Remise'])

            # Q2, Q3, Q4 : Calculs
            ca_brut = prix * quantite
            ca_net = ca_brut * (1 - remise / 100)
            tva = ca_net * 0.20

            # Q5 : Cumul CA Total
            ca_total += ca_net

            # Q6 : Meilleur produit
            if ca_net > meilleur_ca:
                meilleur_ca = ca_net
                meilleur_produit_id = id_p

            # Préparation pour l'export (Q7)
            ligne['CA_Brut'] = round(ca_brut, 2)
            ligne['CA_Net'] = round(ca_net, 2)
            ligne['TVA'] = round(tva, 2)
            lignes_calculees.append(ligne)

    # --- 3. EXPORTATION (Question 7) ---
    with open(fichier_sortie, mode='w', newline='', encoding='utf-8') as f_dest:
        colonnes = list(lignes_calculees[0].keys())
        ecrivain = csv.DictWriter(f_dest, fieldnames=colonnes)
        ecrivain.writeheader()
        ecrivain.writerows(lignes_calculees)

    # --- 4. AFFICHAGE TERMINAL ---
    print("\n" + "=" * 45)
    print("📊 BILAN FINAL - PAR GROUPE DE 3 ÉTUDIANTS")
    print("Encadré par : Mme Imene")
    print("-" * 45)
    print(f"💰 Chiffre d'Affaires Total : {ca_total:.2f} DT")
    print(f"🏆 Produit le plus rentable : ID {meilleur_produit_id} ({meilleur_ca:.2f} DT)")
    print("=" * 45 + "\n")

    # --- 5. VISUALISATION (Le Diagramme) ---
    produits = [ligne['ID'] for ligne in lignes_calculees]
    ca_nets = [ligne['CA_Net'] for ligne in lignes_calculees]

    plt.figure(figsize=(10, 6))
    plt.bar(produits, ca_nets, color='skyblue', edgecolor='navy')

    plt.title('Performance Commerciale par Produit (CA Net)')
    plt.xlabel('ID du Produit le plus rentable')
    plt.ylabel('CA Net (DT)')
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Ajout des valeurs sur les barres
    for i, v in enumerate(ca_nets):
        plt.text(i, v + 0.5, f"{v} DT", ha='center', fontweight='bold')

    print("📈 Génération du diagramme en cours...")
    plt.show()

except Exception as e:
    print(f"❌ Une erreur est survenue : {e}")
