from satisfactory.building import BuildingRecipe, BuildingRessourceExtractor
from satisfactory.domain import BuildingName, MaterialName, MaterialType, RecipeName


class ForeuseMK1(BuildingRessourceExtractor):
    def __init__(
        self,
        material: MaterialName | str,
        material_type: MaterialType | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(
            BuildingName.FOREUSE_MK1, MaterialName(material), MaterialType(material_type), label, clock_speed, q
        )

    def compute(self) -> None:
        self.material_produced[self.material] = self.material_type * 1 * self.computed_q


class ForeuseMK2(BuildingRessourceExtractor):
    def __init__(
        self,
        material: MaterialName | str,
        material_type: MaterialType | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(
            BuildingName.FOREUSE_MK2, MaterialName(material), MaterialType(material_type), label, clock_speed, q
        )

    def compute(self) -> None:
        self.material_produced[self.material] = self.material_type * 2 * self.computed_q


class ForeuseMK3(BuildingRessourceExtractor):
    def __init__(
        self,
        material: MaterialName | str,
        material_type: MaterialType | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(
            BuildingName.FOREUSE_MK3, MaterialName(material), MaterialType(material_type), label, clock_speed, q
        )

    def compute(self) -> None:
        self.material_produced[self.material] = self.material_type * 4 * self.computed_q


class PompeEau(BuildingRessourceExtractor):
    def __init__(self, label: str = "", clock_speed: float = 100, q: float = 1) -> None:
        super().__init__(BuildingName.POMPE_EAU, MaterialName.EAU, MaterialType.PUR, label, clock_speed, q)

    def compute(self) -> None:
        self.material_produced[MaterialName.EAU] = self.material_type * self.computed_q


class PompePetrole(BuildingRessourceExtractor):
    def __init__(
        self, material_type: MaterialType | str, label: str = "", clock_speed: float = 100, q: float = 1
    ) -> None:
        super().__init__(
            BuildingName.POMPE_A_PETROLE,
            MaterialName.PETROLE_BRUT,
            MaterialType(material_type),
            label,
            clock_speed,
            q,
        )

    def compute(self) -> None:
        self.material_produced[MaterialName.PETROLE_BRUT] = self.material_type * 2 * self.computed_q


class FonderieAvancee(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.FONDERIE_AVANCEE, RecipeName(recipe), label, clock_speed, q)


class Constructeur(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.CONSTRUCTEUR, RecipeName(recipe), label, clock_speed, q)


class Assembleuse(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.ASSEMBLEUSE, RecipeName(recipe), label, clock_speed, q)


class Fonderie(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.FONDERIE, RecipeName(recipe), label, clock_speed, q)


class GenerateurCharbon(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.GENERATEUR_CHARBON, RecipeName(recipe), label, clock_speed, q)


class GenerateurCarburant(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.GENERATEUR_CARBURANT, RecipeName(recipe), label, clock_speed, q)


class Faconneuse(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.FACONNEUSE, RecipeName(recipe), label, clock_speed, q)


class Raffinerie(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.RAFFINERIE, RecipeName(recipe), label, clock_speed, q)


class Packageur(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.PACKAGEUR, RecipeName(recipe), label, clock_speed, q)

class Melangeur(BuildingRecipe):
    def __init__(
        self,
        recipe: RecipeName | str,
        label: str = "",
        clock_speed: float = 100,
        q: float = 1,
    ) -> None:
        super().__init__(BuildingName.MELANGEUR, RecipeName(recipe), label, clock_speed, q)