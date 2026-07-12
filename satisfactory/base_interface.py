from __future__ import annotations
from abc import ABC
from collections import Counter, defaultdict
from satisfactory.domain import MaterialName, BuildingName


class BaseInterface(ABC):
    def compute(self) -> None:
        raise NotImplementedError()

    def get_energy_produced(self) -> float:
        raise NotImplementedError()

    def get_materials(self) -> defaultdict[MaterialName, float]:
        """return the material quantities that the base has in stock
        note that the imported material are not considered here. To get them
        use get_accessed_material
        """
        raise NotImplementedError()

    def get_material(self, material: MaterialName) -> float:
        """return the stock quantity for a specific material
        note that the imported material are not considered here. To get them
        use get_accessed_material
        """
        raise NotImplementedError()

    def get_building_count(self) -> Counter[BuildingName]:
        raise NotImplementedError()

    def get_input(self) -> list[MaterialName]:
        raise NotImplementedError()

    def get_output(self) -> list[MaterialName]:
        raise NotImplementedError()

    def get_accessed_material(
        self, material: MaterialName
    ) -> defaultdict[BaseInterface, float]:
        """return material that base can consume, but doesn't directly have"""
        raise NotImplementedError()

    def consume_material(self, material: MaterialName, q: float) -> None:
        raise NotImplementedError()

    def import_from(
        self, other_base: BaseInterface, materials: list[MaterialName] | None = None
    ) -> None:
        raise NotImplementedError()
