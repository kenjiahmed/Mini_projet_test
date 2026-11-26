import pytest
from application.compte import Compte


class TestCompte:
    def setup_method(self):
        """Prépare un compte neuf avant chaque test."""
        self.compte = Compte("Ahmed", 100)

    def teardown_method(self):
        """Libère la référence au compte après chaque test."""
        self.compte = None

    def test_creation_compte(self):
        assert self.compte.titulaire == "Ahmed"
        assert self.compte.solde == 100
        assert self.compte.historique == []

    def test_titulaire_obligatoire(self):
        with pytest.raises(ValueError):
            Compte("", 100)

    def test_deposer(self):
        self.compte.deposer(50)
        assert self.compte.solde == 150
        assert self.compte.historique == [("depot", 50)]

    def test_depot_montant_invalide(self):
        with pytest.raises(ValueError):
            self.compte.deposer(0)

        with pytest.raises(ValueError):
            self.compte.deposer(-10)

    def test_retirer(self):
        self.compte.retirer(30)
        assert self.compte.solde == 70
        assert self.compte.historique == [("retrait", 30)]

    def test_retrait_montant_invalide(self):
        with pytest.raises(ValueError):
            self.compte.retirer(0)

        with pytest.raises(ValueError):
            self.compte.retirer(-10)

    def test_solde_insuffisant(self):
        with pytest.raises(ValueError, match="Solde insuffisant"):
            self.compte.retirer(150)

        assert self.compte.solde == 100

    def test_nombre_operations(self):
        self.compte.deposer(20)
        self.compte.retirer(10)
        assert self.compte.nombre_operations() == 2


def test_compte_vide(compte_vide):
    assert compte_vide.titulaire == "Client Test"
    assert compte_vide.solde == 0
    assert compte_vide.historique == []


def test_compte_approvisionne(compte_approvisionne):
    assert compte_approvisionne.titulaire == "Client Test"
    assert compte_approvisionne.solde == 100
    assert compte_approvisionne.historique == []


# X01 : un compte ne devrait pas accepter un solde initial négatif
def test_X01_solde_initial_negatif():
    with pytest.raises(ValueError):
        Compte("Ali", -5)
