
from docx import Document
from docx.shared import Inches, Pt

anomalies = [
    {
        "id": "X01",
        "titre": "Solde initial négatif",
        "test": "test_X01_solde_initial_negatif",
        "attendu": "La création d'un compte avec un solde initial négatif doit lever ValueError.",
        "observe": 'Compte("Ali", -5) est accepté sans exception.',
        "impact": "Un compte peut être créé avec un solde initial invalide.",
    },
    {
    "id": "X02",
    "titre": "Ligne de commande avec quantité nulle",
    "test": "test_X02_quantite_zero",
    "attendu": "L'ajout d'une ligne avec une quantité nulle doit lever ValueError.",
    "observe": "Commande.ajouter_ligne accepte la quantité nulle.",
    "impact": "Une commande peut contenir une ligne sans aucun article.",
    },
    {
        "id": "X03",
        "titre": "Quantité négative dans une commande",
        "test": "test_X03_quantite_negative",
        "attendu": "L'ajout d'une ligne avec une quantité négative doit lever ValueError.",
        "observe": "Commande.ajouter_ligne accepte la quantité négative.",
        "impact": "Les quantités commandées peuvent être incohérentes.",
    },
    {
        "id": "X04",
        "titre": "Retrait négatif du stock",
        "test": "test_X04_retrait_quantite_negative",
        "attendu": "Le retrait d'une quantité négative doit lever ValueError et préserver le stock.",
        "observe": "Stock.retirer_produit accepte une quantité négative.",
        "impact": "La quantité en stock peut augmenter à la suite d'un retrait invalide.",
    },
    {
        "id": "X05",
        "titre": "Double validation d'une commande",
        "test": "test_X05_double_validation",
        "attendu": "Une seconde validation doit être refusée sans modifier le stock.",
        "observe": "Une seconde invocation de valider() ne lève pas ValueError.",
        "impact": "Le stock peut être débité plusieurs fois pour la même commande.",
    },
    {
        "id": "X06",
        "titre": "Validation non atomique d'une commande",
        "test": "test_X06_deux_lignes_depassent_le_stock",
        "attendu": "Une commande dépassant le stock disponible doit être refusée sans modifier le stock.",
        "observe": "Avec deux lignes de 6 et un stock initial de 10, le stock passe à 4 avant l'échec.",
        "impact": "Le stock est partiellement modifié alors que la commande ne peut pas être exécutée.",
    },
    {
        "id": "X07",
        "titre": "Prix HT négatif",
        "test": "test_X07_prix_ht_negatif",
        "attendu": "Le calcul du prix TTC à partir d'un prix HT négatif doit lever ValueError.",
        "observe": "calculer_prix_ttc(-100) ne lève pas ValueError.",
        "impact": "Un prix TTC incohérent peut être calculé.",
    },
]

doc = Document()
doc.add_heading("Fiches d'anomalies — TP Pytest", level=0)
doc.add_paragraph("Projet : Automatisation des tests logiciels avec Pytest")
doc.add_paragraph("Application testée : Le Savoir")
doc.add_paragraph(
    "Méthode : tests exploratoires. L'application fournie n'a pas été modifiée."
)

for anomalie in anomalies:
    doc.add_page_break()
    doc.add_heading(
        f"Fiche {anomalie['id']} — {anomalie['titre']}", level=1
    )

    champs = [
        ("Identifiant", anomalie["id"]),
        ("Test concerné", anomalie["test"]),
        ("Résultat", "ÉCHEC — anomalie détectée"),
        ("Résultat attendu", anomalie["attendu"]),
        ("Résultat observé", anomalie["observe"]),
        ("Impact potentiel", anomalie["impact"]),
        (
            "Statut",
            "Détectée, non corrigée. La correction est hors du périmètre "
            "des tests sur l'application fournie.",
        ),
    ]

    for label, valeur in champs:
        p = doc.add_paragraph()
        p.add_run(f"{label} : ").bold = True
        p.add_run(valeur)

doc.add_heading("Conclusion", level=1)
doc.add_paragraph(
    "Sept anomalies ont été détectées par les tests exploratoires X01 à X07. "
    "Les tests correspondants restent en échec afin de conserver une preuve "
    "reproductible des défauts observés. La couverture mesurée est de 100 % "
    "pour les instructions et les branches, mais cette couverture ne garantit "
    "pas l'absence de défauts."
)

doc.save("Fiches_anomalies.docx")
print("Document créé : Fiches_anomalies.docx")
