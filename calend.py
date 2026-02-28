import calendar
from datetime import date

# ===== COULEURS ANSI (Zéro installation) =====
CYAN = '\033[96m'
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BOLD = '\033[1m'
END = '\033[0m'

# ===== CONFIGURATION =====
YEAR = 2026
calendar.setfirstweekday(calendar.MONDAY)
today = date.today()

# Largeur fixe pour éviter les décalages
MONTH_WIDTH = 20 
MONTHS_PER_ROW = 3  # Passé à 3 pour une meilleure lisibilité sur petit écran

# ===== FONCTION : GéNéRER UN MOIS ALIGNé =====
def format_month(year, month):
    lines = []

    # 1. Titre du mois (Centré manuellement avant d'ajouter la couleur)
    month_name = calendar.month_name[month]
    title = month_name.center(MONTH_WIDTH)
    lines.append(f"{BOLD}{YELLOW}{title}{END}")

    # 2. En-tète des jours
    lines.append(f"{GREEN}Mo Tu We Th Fr Sa Su{END}")

    # 3. Récupération des semaines
    weeks = calendar.monthcalendar(year, month)

    for week in weeks:
        day_strings = []
        for i, day in enumerate(week):
            if day == 0:
                day_strings.append("  ")
            else:
                # Formatage du chiffre sur 2 caractères
                d_str = f"{day:2d}"
                
                # Couleur : Dimanche en rouge, Aujourd'hui en Cyan, reste en blanc
                if i == 6:
                    day_strings.append(f"{RED}{d_str}{END}")
                elif (day == today.day and month == today.month and year == today.year):
                    day_strings.append(f"{BOLD}{CYAN}{d_str}{END}")
                else:
                    day_strings.append(d_str)
        
        # On assemble la ligne avec un espace entre chaque jour
        lines.append(" ".join(day_strings))

    # 4. On s'assure que chaque mois a exactement 8 lignes pour l'alignement vertical
    while len(lines) < 8:
        lines.append(" " * MONTH_WIDTH)

    return lines

# ===== CONSTRUCTION ET AFFICHAGE =====
# On génére tous les mois d'abord
all_months = [format_month(YEAR, m) for m in range(1, 13)]

print(f"\n{BOLD}{CYAN}      ======== CALENDRIER {YEAR} ========{END}\n")

# Affichage par rangées (3 mois par ligne)
for row_start in range(0, 12, MONTHS_PER_ROW):
    for line_idx in range(8):
        row_str = ""
        for col in range(MONTHS_PER_ROW):
            if row_start + col < 12:
                # On ajoute le mois + un grand espace entre les colonnes
                row_str += all_months[row_start + col][line_idx] + "    "
        print(row_str)
    print() # Espace entre les rangées de mois
