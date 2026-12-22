class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ventes = []
        return cls._instance

    def enregistrer(employe_nom: str, montant: float, categorie: str) -> None:
        RegistreVentes._instance._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})

    def total_par_categorie() -> dict:
        total = {}
        for vente in RegistreVentes._instance._ventes:
            total[vente["categorie"]] = total.get(vente["categorie"], 0) + vente["montant"]
        return total

    def historique() -> list:
        return RegistreVentes._instance._ventes

    def ventes_par_employe(employe_nom: str) -> float:
        total = 0
        for vente in RegistreVentes._instance._ventes:
            if vente["employe"] == employe_nom:
                total += vente["montant"]
        return total

    def transactions_par_employe(employe_nom: str) -> int:
        count = 0
        for vente in RegistreVentes._instance._ventes:
            if vente["employe"] == employe_nom:
                count += 1
        return count