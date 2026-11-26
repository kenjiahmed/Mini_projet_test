import pytest
from application.utilisateur import Utilisateur


@pytest.mark.parametrize("nom,email,age", [
    ("Ali Ben Salah", "ali@mail.com", 22),
    ("Sarra Trabelsi", "sarra@mail.com", 30),
    ("Yassine Gharbi", "yassine@mail.com", 18),
])
def test_inscription_valide(nom, email, age):
    utilisateur = Utilisateur(nom, email, age)
    assert utilisateur.inscrire() is True


@pytest.mark.parametrize("email", [
    "invalid",
    "user@",
    "@mail.com",
    "user@mail",
])
def test_email_invalide(email):
    utilisateur = Utilisateur("Ali", email, 25)
    assert utilisateur.est_email_valide() is False


@pytest.mark.parametrize("age", [15, 17])
def test_utilisateur_mineur(age):
    utilisateur = Utilisateur("Ali", "ali@mail.com", age)

    with pytest.raises(ValueError, match="majeur"):
        utilisateur.inscrire()


@pytest.mark.parametrize("nom", ["", "   "])
def test_nom_vide(nom):
    utilisateur = Utilisateur(nom, "ali@mail.com", 25)

    with pytest.raises(ValueError, match="nom"):
        utilisateur.inscrire()


def test_utilisateur_majeur():
    assert Utilisateur("Ali", "ali@mail.com", 18).est_majeur()


def test_utilisateur_mineur_non_majeur():
    assert not Utilisateur("Ali", "ali@mail.com", 17).est_majeur()

def test_inscription_email_invalide():
    utilisateur = Utilisateur("Ahmed", "email_invalide", 22)

    with pytest.raises(ValueError, match="Email invalide"):
        utilisateur.inscrire()