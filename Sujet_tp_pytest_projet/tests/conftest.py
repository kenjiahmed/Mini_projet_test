import json
from pathlib import Path

import pytest

from application.compte import Compte
from application.stock import Stock


@pytest.fixture(scope="session")
def jeu_de_donnees():
    """Charge les données JSON une seule fois pour toute la session."""
    chemin = Path(__file__).parent.parent / "data" / "tests_data.json"

    with open(chemin, "r", encoding="utf-8") as fichier:
        return json.load(fichier)


@pytest.fixture(scope="module")
def stock_module():
    """Crée un stock contenant les deux livres demandés."""
    stock = Stock()
    stock.ajouter_produit("LIVRE-001", 10)
    stock.ajouter_produit("LIVRE-002", 5)
    return stock


@pytest.fixture
def liste_notes():
    """Fournit une liste de notes pour les tests de calcul."""
    return [10, 12, 14, 16, 18]


@pytest.fixture
def compte_vide():
    """Crée un compte avec un solde initial de zéro."""
    return Compte("Client Test", 0)


@pytest.fixture
def compte_approvisionne():
    """Crée un compte avec un solde initial de 100."""
    return Compte("Client Test", 100)
