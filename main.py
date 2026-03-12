from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List

# ==========================================
# PARTIE 1 : Structure de base (Abstraction)
# ==========================================
class Boisson(ABC):
    @abstractmethod
    def cout(self) -> float:
        pass

    @abstractmethod
    def description(self) -> str:
        pass

    # PARTIE 4 & 6 : Surcharge de l'opérateur +
    def __add__(self, other):
        if isinstance(other, Boisson):
            return CombinaisonBoisson(self, other)
        return NotImplemented

class CombinaisonBoisson(Boisson):
    def __init__(self, b1: Boisson, b2: Boisson):
        self.b1 = b1
        self.b2 = b2

    def cout(self) -> float:
        return self.b1.cout() + self.b2.cout()

    def description(self) -> str:
        return f"{self.b1.description()} + {self.b2.description()}"

# ==========================================
# PARTIE 2 : Boissons concrètes
# ==========================================
class Cafe(Boisson):
    def cout(self) -> float:
        return 2.0

    def description(self) -> str:
        return "Café simple"

class The(Boisson):
    def cout(self) -> float:
        return 1.5

    def description(self) -> str:
        return "Thé"

# ==========================================
# PARTIE 3 & 6 : Décorateurs (Ingrédients)
# ==========================================
class DecorateurBoisson(Boisson):
    def __init__(self, boisson: Boisson):
        self._boisson = boisson

class Lait(DecorateurBoisson):
    def cout(self) -> float:
        return self._boisson.cout() + 0.5

    def description(self) -> str:
        return self._boisson.description() + ", Lait"

class Sucre(DecorateurBoisson):
    def cout(self) -> float:
        return self._boisson.cout() + 0.2

    def description(self) -> str:
        return self._boisson.description() + ", Sucre"

class Caramel(DecorateurBoisson):  # Travail demandé (Partie 6)
    def cout(self) -> float:
        return self._boisson.cout() + 0.7

    def description(self) -> str:
        return self._boisson.description() + ", Caramel"

# ==========================================
# PARTIE 5 : Représentation d'un Client
# ==========================================
@dataclass
class Client:
    nom: str
    numero: int
    points_fidelite: int = 0

# ==========================================
# PARTIE 7 : Gestion des Commandes
# ==========================================
class Commande:
    def __init__(self, client: Client):
        self.client = client
        self.boissons: List[Boisson] = []

    def ajouter_boisson(self, boisson: Boisson):
        self.boissons.append(boisson)

    def calculer_total(self) -> float:
        return sum(b.cout() for b in self.boissons)

    def afficher_commande(self):
        print(f"\n--- Commande de {self.client.nom} (N°{self.client.numero}) ---")
        for b in self.boissons:
            print(f"- {b.description()} : {round(b.cout(), 2)}€")
        print(f"TOTAL : {round(self.calculer_total(), 2)}€")

class CommandeSurPlace(Commande):
    def afficher_commande(self):
        super().afficher_commande()
        print("Service : Sur place (Table réservée)")

class CommandeEmporter(Commande):
    def afficher_commande(self):
        super().afficher_commande()
        print("Service : À emporter (Sac biodégradable inclus)")

class Fidelite:
    def ajouter_points(self, client: Client, montant: float):
        points_gagnes = int(montant)  # 1€ = 1 point
        client.points_fidelite += points_gagnes
        print(f"Fidélité : +{points_gagnes} points ajoutés au compte.")

# PARTIE 7.4 : Héritage Multiple
class CommandeFidele(Commande, Fidelite):
    def valider(self):
        total = self.calculer_total()
        self.afficher_commande()
        self.ajouter_points(self.client, total)
        print(f"Nouveau solde de points : {self.client.points_fidelite}")

# ==========================================
# PARTIE 7.5 : Test du système
# ==========================================
if __name__ == "__main__":
    # 1. Création d'un client
    mon_client = Client(nom="Imane", numero=2026)

    # 2. Création de boissons personnalisées
    boisson1 = Cafe()
    boisson1 = Lait(boisson1)
    boisson1 = Caramel(boisson1)

    boisson2 = The()
    boisson2 = Sucre(boisson2)

    # 3. Test de la combinaison (+)
    menu_mixte = boisson1 + boisson2

    # 4. Gestion de la commande fidèle
    ma_commande = CommandeFidele(mon_client)
    ma_commande.ajouter_boisson(boisson1)
    ma_commande.ajouter_boisson(boisson2)
    ma_commande.ajouter_boisson(menu_mixte)

    # 5. Validation et affichage
    ma_commande.valider()