import pytest
from application.calcul import (
    addition,
    division,
    prix_total,
    appliquer_remise,
    moyenne,
)


@pytest.mark.parametrize("a,b,resultat", [
    (2, 3, 5),
    (-2, 2, 0),
    (0, 0, 0),
])
def test_addition(a, b, resultat):
    assert addition(a, b) == resultat


@pytest.mark.parametrize("a,b,resultat", [
    (10, 2, 5),
    (9, 3, 3),
    (5, 2, 2.5),
])
def test_division(a, b, resultat):
    assert division(a, b) == resultat


def test_division_par_zero():
    with pytest.raises(ValueError):
        division(10, 0)


def test_prix_total():
    assert prix_total(25, 2) == 50


@pytest.mark.parametrize("prix,quantite", [
    (-1, 2),
    (10, -2),
])
def test_prix_total_valeurs_negatives(prix, quantite):
    with pytest.raises(ValueError):
        prix_total(prix, quantite)


def test_appliquer_remise():
    assert appliquer_remise(100, 20) == 80


@pytest.mark.parametrize("pourcentage", [-1, 101])
def test_remise_invalide(pourcentage):
    with pytest.raises(ValueError):
        appliquer_remise(100, pourcentage)


def test_moyenne():
    assert moyenne([10, 15, 20]) == 15


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])


# P01 : partition d'équivalence — une addition avec zéro
def test_P01_addition_avec_zero():
    from application.calcul import addition

    assert addition(0, 7) == 7


# P02 : valeur limite — une remise de 100 %
def test_P02_remise_cent_pourcent():
    from application.calcul import appliquer_remise

    assert appliquer_remise(200, 100) == 0


# P03 : partition d'équivalence — une moyenne avec une seule note
def test_P03_moyenne_une_seule_note():
    from application.calcul import moyenne

    assert moyenne([15]) == 15


