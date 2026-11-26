
import pytest
from application import taux


# T44 : récupérer le taux de TVA avec le délai réseau simulé
def test_recuperer_taux_tva(mocker):
    mocker.patch("application.taux.time.sleep")

    resultat = taux.recuperer_taux_tva()

    assert resultat == 20.0


# T45 : calculer le prix TTC avec un taux de TVA de 20 %
def test_calculer_prix_ttc(mocker):
    mocker.patch(
        "application.taux.recuperer_taux_tva",
        return_value=20.0,
    )

    assert taux.calculer_prix_ttc(100) == 120.0


# C20 : calculer le prix TTC avec un taux de TVA différent
def test_calculer_prix_ttc_taux_different(mocker):
    mocker.patch(
        "application.taux.recuperer_taux_tva",
        return_value=10.0,
    )

    assert taux.calculer_prix_ttc(200) == 220.0


# C21 : vérifier que la récupération du taux est appelée une seule fois
def test_appel_taux_une_fois(mocker):
    mock_taux = mocker.patch(
        "application.taux.recuperer_taux_tva",
        return_value=20.0,
    )

    taux.calculer_prix_ttc(100)

    mock_taux.assert_called_once_with()


# T46 : test lent utilisant le véritable délai de deux secondes
@pytest.mark.slow
def test_T46_recuperer_taux_tva_reel():
    resultat = taux.recuperer_taux_tva()

    assert resultat == 20.0


# X07 : un prix HT négatif devrait être refusé
def test_X07_prix_ht_negatif(mocker):
    mocker.patch(
        "application.taux.recuperer_taux_tva",
        return_value=20.0,
    )

    with pytest.raises(ValueError):
        taux.calculer_prix_ttc(-100)
