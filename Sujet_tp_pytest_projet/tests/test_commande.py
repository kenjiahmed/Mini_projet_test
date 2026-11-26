import pytest
from application.commande import Commande
from application.stock import Stock


@pytest.fixture
def stock():
    s = Stock()
    s.ajouter_produit("LIVRE-001", 10)
    return s


@pytest.fixture
def commande(stock):
    return Commande("Ahmed", stock)


def test_creation_commande(commande):
    assert commande.client == "Ahmed"
    assert commande.lignes == []
    assert commande.statut == "en_attente"


def test_ajouter_ligne(commande):
    commande.ajouter_ligne("LIVRE-001", 25, 2)
    assert len(commande.lignes) == 1
    assert commande.lignes[0]["quantite"] == 2


def test_ajouter_ligne_stock_insuffisant(commande):
    with pytest.raises(ValueError, match="Rupture de stock"):
        commande.ajouter_ligne("LIVRE-001", 25, 20)


def test_total_commande(commande):
    commande.ajouter_ligne("LIVRE-001", 25, 2)
    commande.ajouter_ligne("LIVRE-001", 10, 1)
    assert commande.total() == 60


def test_total_avec_remise(commande):
    commande.ajouter_ligne("LIVRE-001", 100, 1)
    assert commande.total(remise=20) == 80


def test_valider_commande(commande, stock):
    commande.ajouter_ligne("LIVRE-001", 25, 3)
    assert commande.valider() == "validee"
    assert stock.quantite_disponible("LIVRE-001") == 7


def test_valider_commande_vide(commande):
    with pytest.raises(ValueError, match="commande vide"):
        commande.valider()


def test_total_commande_vide(commande):
    assert commande.total() == 0



# X02 : une ligne de commande avec une quantité nulle
def test_X02_quantite_zero(commande):
    with pytest.raises(ValueError):
        commande.ajouter_ligne("LIVRE-001", 25, 0)



# X03 : une quantité négative devrait être refusée
def test_X03_quantite_negative(commande):
    with pytest.raises(ValueError):
        commande.ajouter_ligne("LIVRE-001", 25, -1)


# X05 : valider deux fois ne devrait pas retirer le stock deux fois
def test_X05_double_validation(commande, stock):
    commande.ajouter_ligne("LIVRE-001", 25, 2)

    commande.valider()
    stock_apres_premiere_validation = stock.quantite_disponible("LIVRE-001")

    with pytest.raises(ValueError):
        commande.valider()

    assert stock.quantite_disponible("LIVRE-001") == stock_apres_premiere_validation


# X06 : une commande dépassant le stock cumulé devrait être refusée
def test_X06_deux_lignes_depassent_le_stock(commande, stock):
    commande.ajouter_ligne("LIVRE-001", 25, 6)

    # Le stock contient 10 livres : deux lignes de 6 dépassent le stock.
    commande.ajouter_ligne("LIVRE-001", 25, 6)

    with pytest.raises(ValueError):
        commande.valider()

    assert stock.quantite_disponible("LIVRE-001") == 10
    assert commande.statut == "en_attente"


