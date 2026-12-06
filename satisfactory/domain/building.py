from dataclasses import dataclass, field

from satisfactory.domain import BuildingName, MaterialName, RecipeName

B = BuildingName
R = RecipeName
M = MaterialName


@dataclass
class RecipeModel:
    """
    inputs and outputs are dictionary mapping the material to the quantity per hour
    """

    inputs: dict[MaterialName, float]
    # for electricity producer, output is not mandatory
    outputs: dict[MaterialName, float] = field(default_factory=dict)


@dataclass
class BuildingModel:
    energy_cost: int  # in MW
    recipes: dict[RecipeName, RecipeModel] | None


ALL_BUILDINGS = {
    B.FOREUSE_MK1: BuildingModel(
        energy_cost=5,
        recipes=None,
    ),
    B.FOREUSE_MK2: BuildingModel(
        energy_cost=15,
        recipes=None,
    ),
    B.FOREUSE_MK3: BuildingModel(
        energy_cost=45,
        recipes=None,
    ),
    B.POMPE_EAU: BuildingModel(
        energy_cost=20,
        recipes=None,
    ),
    B.POMPE_A_PETROLE: BuildingModel(
        energy_cost=40,
        recipes=None,
    ),
    B.GENERATEUR_CHARBON: BuildingModel(
        energy_cost=-75,
        recipes={
            R.BRULE_CHARBON: RecipeModel(
                inputs={M.CHARBON: 15, M.EAU: 45},
            ),
            R.BRULE_COKE_PETROLE: RecipeModel(
                inputs={M.COKE_DE_PETROLE: 25, M.EAU: 45},
            ),
        },
    ),
    B.GENERATEUR_CARBURANT: BuildingModel(
        energy_cost=-150,
        recipes={
            R.BRULE_CARBURANT: RecipeModel(
                inputs={M.CARBURANT: 12},
            ),
        },
    ),
    B.FONDERIE_AVANCEE: BuildingModel(
        energy_cost=16,
        recipes={
            R.LINGOT_ACIER: RecipeModel(
                inputs={M.MINERAI_DE_FER: 45, M.CHARBON: 45},
                outputs={M.LINGOT_ACIER: 45},
            ),
            R.LINGOT_ALUMINIUM: RecipeModel(
                inputs={M.REBUTS_ALUMINIUM: 90, M.SILICE: 75},
                outputs={M.LINGOT_ALUMINIUM: 60},
            ),
            R.LINGOT_CATERIUM_TREMPE: RecipeModel(
                inputs={M.MINERAI_DE_CATERIUM: 45, M.COKE_DE_PETROLE: 15},
                outputs={M.LINGOT_CATERIUM: 22.5},
            ),
        },
    ),
    B.FONDERIE: BuildingModel(
        energy_cost=4,
        recipes={
            R.LINGOT_CUIVRE: RecipeModel(
                inputs={M.MINERAI_DE_CUIVRE: 30},
                outputs={M.LINGOT_CUIVRE: 30},
            ),
            R.LINGOT_FER: RecipeModel(
                inputs={M.MINERAI_DE_FER: 30},
                outputs={M.LINGOT_FER: 30},
            ),
            R.LINGOT_CATERIUM: RecipeModel(
                inputs={M.MINERAI_DE_CATERIUM: 45},
                outputs={M.LINGOT_CATERIUM: 15},
            ),
        },
    ),
    B.CONSTRUCTEUR: BuildingModel(
        energy_cost=4,
        recipes={
            R.POUTRE_ACIER: RecipeModel(
                inputs={M.LINGOT_ACIER: 60},
                outputs={M.POUTRE_ACIER: 15},
            ),
            R.TUYAU_ACIER: RecipeModel(
                inputs={M.LINGOT_ACIER: 30},
                outputs={M.TUYAU_ACIER: 20},
            ),
            R.BETON: RecipeModel(
                inputs={M.CALCAIRE: 45},
                outputs={M.BETON: 15},
            ),
            R.FIL_ELECTRIQUE: RecipeModel(
                inputs={M.LINGOT_CUIVRE: 15},
                outputs={M.FIL_ELECTRIQUE: 30},
            ),
            R.CABLE: RecipeModel(
                inputs={M.FIL_ELECTRIQUE: 60},
                outputs={M.CABLE: 30},
            ),
            R.PLAQUE: RecipeModel(
                inputs={M.LINGOT_FER: 30},
                outputs={M.PLAQUE: 20},
            ),
            R.TIGE: RecipeModel(
                inputs={M.LINGOT_FER: 15},
                outputs={M.TIGE: 15},
            ),
            R.VIS: RecipeModel(
                inputs={M.TIGE: 10},
                outputs={M.VIS: 40},
            ),
            R.CRISTAL_DE_QUARTZ: RecipeModel(
                inputs={M.QUARTZ_BRUT: 37.5},
                outputs={M.CRISTAL_DE_QUARTZ: 22.5},
            ),
            R.SILICE: RecipeModel(
                inputs={M.QUARTZ_BRUT: 22.5},
                outputs={M.SILICE: 37.5},
            ),
            R.TOLE_CUIVRE: RecipeModel(
                inputs={M.LINGOT_CUIVRE: 20},
                outputs={M.TOLE_CUIVRE: 10},
            ),
            R.BIDON_VIDE: RecipeModel(
                inputs={M.PLASTIQUE: 30},
                outputs={M.BIDON_VIDE: 60},
            ),
            R.FILACTIF: RecipeModel(
                inputs={M.LINGOT_CATERIUM: 12},
                outputs={M.FILACTIF: 60},
            ),
            R.BOITIERS_EN_ALUMINIUM: RecipeModel(
                inputs={M.LINGOT_ALUMINIUM: 90},
                outputs={M.BOITIERS_EN_ALUMINIUM: 60},
            ),
            R.FIL_CATERIUM: RecipeModel(
                inputs={M.LINGOT_CATERIUM: 15},
                outputs={M.FIL_ELECTRIQUE: 120},
            ),
            R.POUDRE_CUIVRE: RecipeModel(
                inputs={M.LINGOT_CUIVRE: 300},
                outputs={M.POUDRE_CUIVRE: 50},
            ),
            R.RESERVOIR_VIDE: RecipeModel(
                inputs={M.LINGOT_ALUMINIUM: 60},
                outputs={M.RESERVOIR_VIDE: 60},
            ),
        },
    ),
    B.ASSEMBLEUSE: BuildingModel(
        energy_cost=15,
        recipes={
            R.POUTRE_BETON_ARME: RecipeModel(
                inputs={M.POUTRE_ACIER: 18, M.BETON: 36},
                outputs={M.POUTRE_BETON_ARME: 6},
            ),
            R.STATOR: RecipeModel(
                inputs={M.TUYAU_ACIER: 15, M.FIL_ELECTRIQUE: 40},
                outputs={M.STATOR: 5},
            ),
            R.STATOR_EN_FILACTIF: RecipeModel(
                inputs={M.TUYAU_ACIER: 16, M.FILACTIF: 60},
                outputs={M.STATOR: 8},
            ),
            R.MOTEUR: RecipeModel(
                inputs={M.STATOR: 10, M.ROTOR: 10},
                outputs={M.MOTEUR: 5},
            ),
            R.PLAQUE_DE_FER_RENFORCEE: RecipeModel(
                inputs={M.PLAQUE: 30, M.VIS: 60},
                outputs={M.PLAQUE_DE_FER_RENFORCEE: 5},
            ),
            R.CADRE_MODULAIRE: RecipeModel(
                inputs={M.PLAQUE_DE_FER_RENFORCEE: 3, M.TIGE: 12},
                outputs={M.CADRE_MODULAIRE: 2},
            ),
            R.ROTOR: RecipeModel(
                inputs={M.TIGE: 20, M.VIS: 100},
                outputs={M.ROTOR: 4},
            ),
            R.CIRCUIT_IMPRIME_EN_SILICIUM: RecipeModel(
                inputs={M.TOLE_CUIVRE: 27.5, M.SILICE: 11},
                outputs={M.CIRCUIT_IMPRIME: 12.5},
            ),
            R.CONTROLEUR_IA: RecipeModel(
                inputs={M.TOLE_CUIVRE: 25, M.FILACTIF: 100},
                outputs={M.CONTROLEUR_IA: 5},
            ),
            R.CIRCUIT_IMPRIME: RecipeModel(
                inputs={M.TOLE_CUIVRE: 15, M.PLASTIQUE: 30},
                outputs={M.CIRCUIT_IMPRIME: 7.5},
            ),
            R.TOLE_ALIMINIUM: RecipeModel(
                inputs={M.LINGOT_ALUMINIUM: 30, M.LINGOT_CUIVRE: 10},
                outputs={M.TOLE_ALIMINIUM: 30},
            ),
            R.CONTROLEUR_IA_PLASTIQUE: RecipeModel(
                inputs={M.FILACTIF: 120, M.PLASTIQUE: 28},
                outputs={M.CONTROLEUR_IA: 8},
            ),
            R.TIGE_CONTROLE_ELECTROMAGNETIQUE: RecipeModel(
                inputs={M.STATOR: 6, M.CONTROLEUR_IA: 4},
                outputs={M.TIGE_CONTROLE_ELECTROMAGNETIQUE: 4},
            ),
            R.DISSIPATEUR_CHALEUR: RecipeModel(
                inputs={M.TOLE_CUIVRE: 7.5*3, M.TOLE_ALIMINIUM: 7.5*5},
                outputs={M.DISSIPATEUR_CHALEUR: 7.5},
            ),
        },
    ),
    B.FACONNEUSE: BuildingModel(
        energy_cost=55,
        recipes={
            R.CADRE_MODULAIRE_LOURD: RecipeModel(
                inputs={
                    M.CADRE_MODULAIRE: 10,
                    M.TUYAU_ACIER: 40,
                    M.POUTRE_BETON_ARME: 10,
                    M.VIS: 240,
                },
                outputs={M.CADRE_MODULAIRE_LOURD: 2},
            ),
            R.ORDINATEUR: RecipeModel(
                inputs={
                    M.CIRCUIT_IMPRIME: 10,
                    M.CABLE: 20,
                    M.PLASTIQUE: 40,
                },
                outputs={M.ORDINATEUR: 2.5},
            ),
            R.CONNECTEUR_HAUTE_VITESSE: RecipeModel(
                inputs={
                    M.FILACTIF: 210,
                    M.CABLE: 37.5,
                    M.CIRCUIT_IMPRIME: 3.75,
                },
                outputs={M.CONNECTEUR_HAUTE_VITESSE: 3.75},
            ),
            R.OSCILLATEUR_A_CRISTAL: RecipeModel(
                inputs={
                    M.CRISTAL_DE_QUARTZ: 18,
                    M.PLAQUE_DE_FER_RENFORCEE: 2.5,
                    M.CABLE: 14,
                },
                outputs={M.OSCILLATEUR_A_CRISTAL: 3.75},
            ),
            R.SUPERORDINATEUR: RecipeModel(
                inputs={
                    M.ORDINATEUR: 7.5,
                    M.CONTROLEUR_IA: 3.75,
                    M.CONNECTEUR_HAUTE_VITESSE: 5.625,
                    M.PLASTIQUE: 52.5,
                },
                outputs={M.SUPERORDINATEUR: 1.875},
            ),
            R.BARRE_URANIUM: RecipeModel(
                inputs={M.CELLULE_URANIUM: 20, M.POUTRE_BETON_ARME: 1.2, M.TIGE_CONTROLE_ELECTROMAGNETIQUE: 2},
                outputs={M.BARRE_URANIUM: 0.4},
            ),
        },
    ),
    B.RAFFINERIE: BuildingModel(
        energy_cost=30,
        recipes={
            R.CAOUTCHOUC: RecipeModel(
                inputs={M.PETROLE_BRUT: 30},
                outputs={M.CAOUTCHOUC: 20, M.RESIDUS_DE_PETROLE_LOURD: 20},
            ),
            R.PLASTIQUE: RecipeModel(
                inputs={M.PETROLE_BRUT: 30},
                outputs={M.PLASTIQUE: 20, M.RESIDUS_DE_PETROLE_LOURD: 10},
            ),
            R.COKE_DE_PETROLE: RecipeModel(
                inputs={M.RESIDUS_DE_PETROLE_LOURD: 40},
                outputs={M.COKE_DE_PETROLE: 120},
            ),
            R.CARBURANT_RESIDUEL: RecipeModel(
                inputs={M.RESIDUS_DE_PETROLE_LOURD: 60},
                outputs={M.CARBURANT: 40},
            ),
            R.SOLUTION_ALUMINE: RecipeModel(
                inputs={M.BAUXITE: 120, M.EAU: 180},
                outputs={M.SOLUTION_ALUMINE: 120, M.SILICE: 50},
            ),
            R.REBUTS_ALIMINIUM: RecipeModel(
                inputs={M.SOLUTION_ALUMINE: 240, M.CHARBON: 120},
                outputs={M.REBUTS_ALUMINIUM: 360, M.EAU: 120},
            ),
            R.ACIDE_SULFURIQUE: RecipeModel(
                inputs={M.SOUFRE: 50, M.EAU: 50},
                outputs={M.ACIDE_SULFURIQUE: 50},
            ),
        },
    ),
    B.PACKAGEUR: BuildingModel(
        energy_cost=10,
        recipes={
            R.CARBURANT_CONDITIONNE: RecipeModel(
                {M.BIDON_VIDE: 40, M.CARBURANT: 40},
                outputs={M.CARBURANT_CONDITIONNE: 40},
            ),
            R.RESIDUS_PETROLE_LOURD_CONDITIONNE: RecipeModel(
                {M.BIDON_VIDE: 30, M.RESIDUS_DE_PETROLE_LOURD: 30},
                outputs={M.RESIDUS_PETROLE_LOURD_CONDITIONNE: 30},
            ),
        },
    ),

    B.MELANGEUR: BuildingModel(
        energy_cost=75,
        recipes={
            R.CELLULE_URANIUM: RecipeModel(
                {M.URANIUM: 50, M.ACIDE_SULFURIQUE: 40, M.BETON: 15},
                outputs={M.CELLULE_URANIUM: 25, M.ACIDE_SULFURIQUE: 10},
            ),
        },
    ),
}
