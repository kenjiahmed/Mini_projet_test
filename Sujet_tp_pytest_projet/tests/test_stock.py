import sys
import pytest
from application.stock import Stock


@pytest.fixture
def stock():
    """Crée un stock indépendant pour éviter les dépendances entre tests."""
    s = Stock()
    s.ajouter_produit("LIVRE-001", 10)
    s.ajouter_produit("LIVRE-002", 5)
    return s


# T30 : ajout d'un produit
def test_T30_ajouter_produit(stock):
    stock.ajouter_produit("LIVRE-001", 3)
    assert stock.quantite_disponible("LIVRE-001") == 13


# T31 : refus d'une quantité négative
def test_T31_ajouter_quantite_negative(stock):
    with pytest.raises(ValueError, match="quantité ne peut pas être négative"):
        stock.ajouter_produit("LIVRE-003", -1)


# T32 : retrait d'un produit
def test_T32_retirer_produit(stock):
    stock.retirer_produit("LIVRE-001", 3)
    assert stock.quantite_disponible("LIVRE-001") == 7


# T33 : refus d'un retrait supérieur au stock disponible
def test_T33_retirer_plus_que_stock(stock):
    with pytest.raises(ValueError, match="Stock insuffisant"):
        stock.retirer_produit("LIVRE-001", 20)

    assert stock.quantite_disponible("LIVRE-001") == 10


# T34 : vérification de la disponibilité
@pytest.mark.parametrize(
    "reference, quantite, attendu",
    [
        ("LIVRE-001", 5, True),
        ("LIVRE-001", 11, False),
    ],
)
def test_T34_est_disponible(stock_module, reference, quantite, attendu):
    assert stock_module.est_disponible(reference, quantite) is attendu


# T35 : fonctionnalité de réservation non développée
@pytest.mark.skip(
    reason="T35 : la fonctionnalité de réservation n'est pas développée."
)
def test_T35_reservation_non_developpee():
    pytest.fail("La réservation n'est pas encore implémentée.")


# T36 : test réservé à Linux et macOS, ignoré sous Windows
@pytest.mark.skipif(
    sys.platform == "win32",
    reason="T36 : ce test est réservé aux systèmes Linux et macOS."
)
def test_T36_systeme_linux_macos():
    assert sys.platform in ("linux", "darwin")


# C14 : ajouter zéro quantité
def test_C14_ajouter_zero(stock):
    stock.ajouter_produit("LIVRE-001", 0)
    assert stock.quantite_disponible("LIVRE-001") == 10


# C15 : cumuler deux ajouts
def test_C15_cumul_ajouts(stock):
    stock.ajouter_produit("LIVRE-001", 5)
    stock.ajouter_produit("LIVRE-001", 3)
    assert stock.quantite_disponible("LIVRE-001") == 18


# C16 : rechercher une référence inconnue
def test_C16_reference_inconnue(stock):
    assert stock.quantite_disponible("INCONNU") == 0


# C17 : retirer tout le stock
def test_C17_retirer_tout_le_stock(stock):
    stock.retirer_produit("LIVRE-001", 10)
    assert stock.quantite_disponible("LIVRE-001") == 0
    assert stock.est_disponible("LIVRE-001") is False


# X04 : un retrait négatif devrait être refusé et laisser le stock inchangé
def test_X04_retrait_quantite_negative(stock):
    quantite_initiale = stock.quantite_disponible("LIVRE-001")

    with pytest.raises(ValueError):
        stock.retirer_produit("LIVRE-001", -3)

    assert stock.quantite_disponible("LIVRE-001") == quantite_initiale
