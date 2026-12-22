from abc import ABC, abstractmethod
# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================
class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        self._ventes = []
        
    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        self._ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})
        
    def total_par_categorie(self) -> dict:
        totaux = {}
        for v in self._ventes:
            totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
        return totaux
        
    def historique(self) -> list:
        return list(self._ventes)

    def ventes_par_employe(self, employe_nom: str) -> list:
        return [v for v in self._ventes if v["employe"] == employe_nom]

    def transactions_par_employe(self, employe_nom: str) -> int:
        return sum(1 for v in self._ventes if v["employe"] == employe_nom)



class ComposantVentes(ABC):

    def __init__(self, nom: str):
        self._nom = nom

    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass
    
    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass
# ============================================================
# Employe (Feuille)
# ============================================================
class Employe(ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
    
    @property
    def nom(self) -> str:
        return self._nom

    def ventes_totales(self) -> float:
        registre = RegistreVentes()
        ventes = registre.ventes_par_employe(self._nom)
        return sum(v["montant"] for v in ventes)

    def nombre_transactions(self) -> int:
        registre = RegistreVentes()
        return registre.transactions_par_employe(self._nom)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")



# ============================================================
# Succursale (Composite)
# ============================================================

class Succursale(ComposantVentes):
    def __init__(self, nom: str) -> None:
        super().__init__(nom)
        self._employes = list[ComposantVentes] = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, employe: ComposantVentes) -> None:
        self._employes.append(employe)

    def ventes_totales(self) -> float:
        return sum(e.ventes_totales() for e in self._employes)

    def nombre_transactions(self) -> int:
        return sum(e.nombre_transactions() for e in self._employes)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._employes:
            e.afficher(indent + 1)


# ============================================================
# Region (Composite)
# ============================================================

class Region(ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._succursales = list[ComposantVentes] = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, succursale: ComposantVentes) -> None:
        self._succursales.append(succursale)

    def ventes_totales(self) -> float:
        return sum(s.ventes_totales() for s in self._succursales)

    def nombre_transactions(self) -> int:
        return sum(s.nombre_transactions() for s in self._succursales)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._succursales:
            s.afficher(indent + 1)


# ============================================================
# Compagnie (Composite)
# ============================================================

class Compagnie(ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._regions = list[ComposantVentes] = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, region: ComposantVentes) -> None:
        self._regions.append(region)

    def ventes_totales(self) -> float:
        return sum(r.ventes_totales() for r in self._regions)

    def nombre_transactions(self) -> int:
        return sum(r.nombre_transactions() for r in self._regions)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._regions:
            r.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter_employe(alice)
    montreal.ajouter_employe(bob)

    laval = Succursale("Laval")
    laval.ajouter_employe(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter_succursale(montreal)
    quebec.ajouter_succursale(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter_region(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")