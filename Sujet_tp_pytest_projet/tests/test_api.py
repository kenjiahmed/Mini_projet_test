import pytest
from application.api import rechercher_livre


def test_rechercher_livre_succes(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "titre": "Python",
        "auteur": "Ahmed",
    }

    mock_get = mocker.patch(
        "application.api.requests.get",
        return_value=mock_response,
    )

    resultat = rechercher_livre("1234567890")

    assert resultat["titre"] == "Python"
    assert resultat["auteur"] == "Ahmed"
    mock_get.assert_called_once_with(
        "https://api-livres.example.com/isbn/1234567890",
        timeout=5,
    )


def test_rechercher_livre_introuvable(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 404

    mocker.patch(
        "application.api.requests.get",
        return_value=mock_response,
    )

    with pytest.raises(ValueError, match="Livre introuvable"):
        rechercher_livre("0000000000")


def test_rechercher_livre_erreur_serveur(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 500

    mocker.patch(
        "application.api.requests.get",
        return_value=mock_response,
    )

    with pytest.raises(ValueError, match="Livre introuvable"):
        rechercher_livre("9999999999")