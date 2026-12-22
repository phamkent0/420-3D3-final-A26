from abc import ABC, abstractmethod
from composant import ComposantVentes

@abstractmethod
class Composite(ComposantVentes, ABC):

    def __init__ (self, nom: str):
        super().__init__(nom)
        self._enfants: list[ComposantVentes] = []

    def enfants(self) -> list[ComposantVentes]:
        return self._enfants

    def ajouter(self, enfant: ComposantVentes) -> None:
        self._enfants.append(enfant)