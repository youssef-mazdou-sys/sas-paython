"""Vérifie un challenge. Exemple : python verifier.py course_en_taxi.py"""
import os
import subprocess
import sys
from pathlib import Path

# Programme avec input() : (saisies, textes attendus dans l'affichage)
# Fonction : ("appel", valeur attendue)
CAS = {
    "se_presenter": [(["Lina", "22"], ["Lina", "22"]), (["Omar", "35"], ["Omar", "35"])],
    "distance_entre_deux_points": [(["0", "0", "3", "4"], ["5.00"]), (["2", "2", "2", "2"], ["0.00"]), (["-1", "0.5", "2", "4.5"], ["5.00"])],
    "ticket_de_caisse": [(["Cahier", "12.5", "3", "10"], ["37.50", "3.75", "33.75"]), (["Stylo", "4", "1", "0"], ["4.00", "0.00"])],
    "course_en_taxi": [(["10", "14"], ["10.00"]), (["10", "19"], ["10.00"]), (["10", "20"], ["15.00"]), (["10", "5"], ["15.00"]), (["10", "6"], ["10.00"]), (["-5", "10"], ["erreur"]), (["10", "24"], ["erreur"])],
    "signe_d_un_produit": [(["-3", "4"], ["négatif"]), (["-3", "-4"], ["positif"]), (["0", "5"], ["nul"]), (["2", "6"], ["positif"])],
    "mention_d_une_note": [(["10"], ["passable"]), (["9.99"], ["non admis"]), (["12"], ["assez bien"]), (["16"], ["très bien"]), (["21"], ["invalide"])],
    "somme_de_1_a_n": [(["5"], ["15"]), (["0"], ["0"]), (["100"], ["5050"])],
    "table_de_multiplication": [(["3"], ["3 x 1 = 3", "3 x 10 = 30"]), (["7"], ["7 x 8 = 56"])],
    "le_nombre_mystere": [(["50", "20", "37"], ["trop grand", "trop petit", "3 essais"]), (["37"], ["1 essai"])],
    "le_taxi_en_fonction": [("prix_course(10, 19)", 10), ("prix_course(10, 20)", 15), ("prix_course(10, 5)", 15), ("prix_course(10, 6)", 10)],
    "renvoyer_deux_valeurs": [("calculation(12, 5)", (17, 7)), ("calculation(5, 12)", (17, -7))],
    "factorielle_et_carre_parfait": [("factorielle(5)", 120), ("factorielle(0)", 1), ("est_carre_parfait(49)", True), ("est_carre_parfait(50)", False), ("est_carre_parfait(0)", True)],
    "inverser_un_texte": [("inverser('Salam')", "malaS"), ("inverser('')", ""), ("inverser('a')", "a")],
    "controler_un_code": [("code_valide('ENAA-024')", True), ("code_valide(' enaa-024 ')", True), ("code_valide('ENAA-24')", False), ("code_valide('ENAA-0A4')", False), ("code_valide('SIMP-024')", False)],
    "les_notes_au_dessus_de_la_moyenne": [("au_dessus_moyenne([12, 4, 14, 11, 18, 13, 7, 10, 5, 9, 15, 8, 14, 16])", [12, 14, 18, 13, 15, 14, 16]), ("moyenne([10, 20])", 15), ("au_dessus_moyenne([8, 8])", [])],
    "compter_une_valeur": [("compter(23, [7, 23, 5, 23, 7, 19, 23, 12, 29])", 3), ("compter(7, [7, 23, 5, 23, 7, 19, 23, 12, 29])", 2), ("compter(99, [7, 23])", 0)],
    "chercher_une_position": [("rechercheElement(7, [7, 23, 5, 23])", 0), ("rechercheElement(23, [7, 23, 5, 23])", 1), ("rechercheElement(99, [7, 23, 5, 23])", None)],
    "nettoyer_des_mesures": [("controler([12, None, -3, 25, 18, 'STOP', 30])", ([0, 4], [12, 18])), ("controler(['STOP', 5])", ([], []))],
    "bonus_mots_communs": [("mots_communs('Le langage Python est très populaire', 'Python est un langage puissant')", ["langage", "python", "est"]), ("mots_communs('Oui oui', 'OUI')", ["oui"])],
    "separer_un_stock": [("separer(['Stylo', 25, 'Classeur', 100, 'Crayon', 12, 'Surligneur', 40, 'Feutre', 5])", (["Classeur", "Crayon", "Feutre", "Stylo", "Surligneur"], [100, 40, 25, 12, 5]))],
    "nettoyer_une_liste_d_inscrits": [("nettoyer_inscrits(inscrits)", (["lina@example.com", "nora@example.com", "omar@example.com"], ["", "nora.example.com", None])), ("nettoyer_inscrits([])", ([], []))],
    "admis_et_non_admis": [("repartir({'Nora': 10.0, 'Malak': 8.7, 'Manal': 20.0})", ({"Nora": 10.0, "Manal": 20.0}, {"Malak": 8.7})), ("repartir({})", ({}, {}))],
    "classement_d_une_classe": [("[e['nom'] for e in classement(eleves)]", ["Lina", "Nora", "Amine"]), ("nombre_admis(eleves)", 2)],
    "trier_un_stock": [("list(trier_stock({'Stylo': 25, 'Cahier': 10, 'Gomme': 8, 'Règle': 10}))", ["Gomme", "Cahier", "Règle", "Stylo"])],
    "lire_et_corriger_du_code": [("moyenne([10, 20])", 15), ("moyenne([8])", 8), ("produit([2, 5])", 10), ("produit([7])", 7)],
    "cinq_fonctions": [("tarif_bus(11)", 4), ("tarif_bus(12)", 6), ("tarif_bus(18)", 8), ("tarif_bus(65)", 5), ("tarif_bus(-1)", None),
                ("somme_pairs(10)", 30), ("somme_pairs(1)", 0), ("nb_voyelles('Beni Mellal')", 4), ("nb_voyelles('')", 0),
                ("indice_max([4, 9, 2, 9])", 1), ("indice_max([-5, -2])", 1), ("indice_max([])", None),
                ("a_commander({'Stylo': 25, 'Cahier': 4, 'Gomme': 10}, 10)", {"Cahier": 4}), ("a_commander({}, 5)", {})],
    "commandes": [("chercher_commande(commandes, 3)['client']", "Nora"), ("chercher_commande(commandes, 99)", None), ("[c['id'] for c in trier_par_montant(commandes)][:3]", [3, 6, 1]), ("problemes(commandes[3])", ["montant négatif"]), ("total_par_statut(commandes)", {"payée": 930, "en attente": 400, "annulée": 120})],
    "rapport_texte": [([], ["Lina : OK", "Nora : À vérifier", "Fin du rapport"])],
    "sauvegarder_des_commandes": [("charger('fichier_absent.json')", []), ("(sauvegarder('essai.json', commandes), charger('essai.json'))[1]", [{"client": "Lina", "montant": 250}, {"client": "Hélène", "montant": 480}]), ("'Hélène' in open('essai.json', encoding='utf-8').read()", True)],
    "bonus_rassembler_des_fichiers": [([], ["Jour 1 : OK\nJour 2 : OK"])],
    "une_saisie_qui_ne_casse_pas": [(["10", "20"], ["15.00"]), (["abc", "20"], ["erreur"]), (["-5", "10"], ["erreur"])],
    "trier_des_fiches": [("len(trier_fiches(fiches)[0])", 2), ("trier_fiches(fiches)[1]", ["fiche 2 : nom vide", "fiche 3 : âge non numérique", "fiche 4 : âge hors limites"])],
}


def lancer(arguments, saisie, dossier):
    environnement = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run([sys.executable, *arguments], input=saisie, cwd=dossier, env=environnement,
                          capture_output=True, encoding="utf-8", timeout=10)


def tester(chemin):
    if chemin.stem not in CAS:
        print("Nom de fichier inconnu. Noms possibles :", ", ".join(CAS))
        return False
    tout_bon = True
    for entree, attendu in CAS[chemin.stem]:
        if isinstance(entree, list):
            r = lancer([chemin.name], "\n".join(entree) + "\n", chemin.parent)
            affichage = r.stdout.lower()
            ok = r.returncode == 0 and all(texte.lower() in affichage for texte in attendu)
            nom, obtenu = "saisies " + str(entree), r.stdout.strip()
        else:
            r = lancer(["-c", f"from {chemin.stem} import *\nprint(); print(repr({entree}))"], "", chemin.parent)
            obtenu = r.stdout.strip().split("\n")[-1]
            ok = r.returncode == 0 and eval(obtenu) == attendu
            nom = entree
        if r.returncode != 0:
            obtenu = r.stderr.strip().split("\n")[-1]
        print(("OK     " if ok else "ERREUR ") + nom)
        if not ok:
            print("        attendu :", attendu, "| obtenu :", obtenu)
            tout_bon = False
    return tout_bon


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Utilisation : python verifier.py mon_fichier.py")
    else:
        tester(Path(sys.argv[1]).resolve())