from pathlib import Path

from satisfactory.base import Base
from satisfactory.domain import MaterialName, MaterialType, RecipeName
from satisfactory.plotter import plotter
from satisfactory.specific_buildings import (
    Assembleuse,
    Constructeur,
    Faconneuse,
    Fonderie,
    FonderieAvancee,
    ForeuseMK1,
    ForeuseMK2,
    ForeuseMK3,
    GenerateurCharbon,
    PompeEau,
    PompePetrole,
    Raffinerie,
    Packageur,
    Melangeur,
)

M = MaterialName
T = MaterialType
R = RecipeName

base = Base("Everything")



base.add_all_connected(
    "acier",
    [
        ForeuseMK2(M.CHARBON, T.NORMAL, q=1, clock_speed=200),
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=1, clock_speed=200),
        FonderieAvancee(R.LINGOT_ACIER, q=6),
        poutre_acier := Constructeur(R.POUTRE_ACIER, q=1),
        toyau_acier := Constructeur(R.TUYAU_ACIER, q=6),
        # ForeuseMK1(M.MINERAI_DE_FER, T.NORMAL, q=1),
        # ForeuseMK1(M.CHARBON, T.NORMAL, q=1),
        ForeuseMK2(M.MINERAI_DE_CATERIUM, T.PUR, q=1),
        Fonderie(R.LINGOT_CATERIUM, q=6),
        Constructeur(R.FILACTIF, q=7),
        stator := Assembleuse(R.STATOR_EN_FILACTIF, q=2),
        assembleuse_poutre := Assembleuse(R.POUTRE_BETON_ARME, q=2),

        ForeuseMK2(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1),
        Fonderie(R.LINGOT_CUIVRE, q=6),
        Constructeur(R.TOLE_CUIVRE, q=4),

        controleur_ia := Assembleuse(R.CONTROLEUR_IA, q=3),
        tige_controle_elec := Assembleuse(R.TIGE_CONTROLE_ELECTROMAGNETIQUE, q=3),

    ],
)

base.add_all_connected(
    "nucléaire",
    [
        ForeuseMK2(M.SOUFRE, T.PUR, q=1),
        PompeEau(q=1),
        ForeuseMK3(M.URANIUM, T.IMPUR, q=1),
        Raffinerie(R.ACIDE_SULFURIQUE, q=2),

        ForeuseMK2(M.CALCAIRE, T.NORMAL, q=1),
        Constructeur(R.BETON, q=4),

        Melangeur(R.CELLULE_URANIUM, q=2),



        barre_uranium := Faconneuse(R.BARRE_URANIUM, q=2),
    ]
)

tige_controle_elec.to(barre_uranium)
assembleuse_poutre.to(barre_uranium)

base.add_all_connected(
    "superordi",
    [
        PompePetrole(T.NORMAL, q=2, clock_speed=200),
        PompePetrole(T.IMPUR, q=2, clock_speed=200),
        Raffinerie(R.PLASTIQUE, q=17),
        Raffinerie(R.COKE_DE_PETROLE, q=5),
        ForeuseMK2(M.MINERAI_DE_CATERIUM, T.NORMAL, q=1),
        ForeuseMK2(M.MINERAI_DE_CATERIUM, T.PUR, q=1, clock_speed=250),
        FonderieAvancee(R.LINGOT_CATERIUM_TREMPE, q=7),
        Constructeur(R.FILACTIF, q=12),
        Assembleuse(R.CONTROLEUR_IA_PLASTIQUE, q=1),
        Constructeur(R.FIL_CATERIUM, q=4),
        Constructeur(R.CABLE, q=8),
        ForeuseMK2(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1, clock_speed=200),
        Fonderie(R.LINGOT_CUIVRE, q=8),
        Constructeur(R.TOLE_CUIVRE, q=6),
        # Constructeur(R.FIL_ELECTRIQUE, q=8),
        # Constructeur(R.CABLE, q=4),
        Assembleuse(R.CIRCUIT_IMPRIME, q=4),
        Faconneuse(R.CONNECTEUR_HAUTE_VITESSE, q=2),
        Faconneuse(R.ORDINATEUR, q=3),
        Faconneuse(R.SUPERORDINATEUR, q=1),
    ],
)


base.add_all_connected(
    "Bauxite",
    [
        ForeuseMK2(M.QUARTZ_BRUT, T.NORMAL, q=1),
        Constructeur(R.SILICE, q=4),
        ForeuseMK2(M.BAUXITE, T.PUR, q=1),
        ForeuseMK2(M.CHARBON, T.PUR, q=1),
        PompeEau(q=4),
        Raffinerie(R.SOLUTION_ALUMINE, q=2),
        Raffinerie(R.REBUTS_ALIMINIUM, q=1),
        FonderieAvancee(R.LINGOT_ALUMINIUM, q=4),
        ForeuseMK2(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1),
        Fonderie(R.LINGOT_CUIVRE, q=4),
        Assembleuse(R.TOLE_ALIMINIUM, q=3),
        Constructeur(R.BOITIERS_EN_ALUMINIUM, q=1),
    ],
)

base.add_all_connected(
    "quartz 2",
    [
        ForeuseMK2(M.QUARTZ_BRUT, T.PUR, q=1),
        Constructeur(R.CRISTAL_DE_QUARTZ, q=4),
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=2),
        Fonderie(R.LINGOT_FER, q=8),
        Constructeur(R.PLAQUE, q=5),
        Constructeur(R.TIGE, q=6),
        Constructeur(R.VIS, q=5),
        Assembleuse(R.PLAQUE_DE_FER_RENFORCEE, q=3),
        ForeuseMK2(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1),
        Fonderie(R.LINGOT_CUIVRE, q=4),
        Constructeur(R.FIL_ELECTRIQUE, q=8),
        Constructeur(R.CABLE, q=4),
        Faconneuse(R.OSCILLATEUR_A_CRISTAL, q=5),
    ],
)

base.add_all_connected(
    "energie lac",
    [
        ForeuseMK2(M.CHARBON, T.IMPUR, q=1, clock_speed=200),
        ForeuseMK2(M.CHARBON, T.NORMAL, q=2, clock_speed=200),
        PompeEau(q=16),
        GenerateurCharbon(R.BRULE_CHARBON, q=40),
    ],
)


base.add_all_connected(
    "energie",
    [
        ForeuseMK2(M.CHARBON, T.IMPUR, q=2, clock_speed=200),
        ForeuseMK2(M.CHARBON, T.NORMAL, q=1, clock_speed=200),
        PompeEau(q=8),
        GenerateurCharbon(R.BRULE_CHARBON, q=18),
    ],
)

base.add_all_connected(
    "petrol2",
    [
        PompePetrole(T.NORMAL, q=2),
        plastique := Raffinerie(R.PLASTIQUE, q=8),
    ],
)

base.add_all_connected(
    "petrol",
    [
        PompePetrole(T.IMPUR, q=2),
        PompePetrole(T.NORMAL, q=1),
        Raffinerie(R.CAOUTCHOUC, q=1),
        plastique := Raffinerie(R.PLASTIQUE, q=7),
        # Raffinerie(R.CARBURANT_RESIDUEL, q=3),
        Constructeur(R.BIDON_VIDE, q=1),
        Packageur(R.CARBURANT_CONDITIONNE, q=2),
    ],
)

base.add_all_connected(
    "ordinateur",
    [
        ForeuseMK2(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1),
        Fonderie(R.LINGOT_CUIVRE, q=4),
        Constructeur(R.TOLE_CUIVRE, q=4),
        Constructeur(R.FIL_ELECTRIQUE, q=4),
        Constructeur(R.CABLE, q=2),
        a := Assembleuse(R.CIRCUIT_IMPRIME, q=3),
        f := Faconneuse(R.ORDINATEUR, q=2),
    ],
)
plastique.to(a)
plastique.to(f)


base.add_all_connected(
    "acier desert",
    [
        ForeuseMK1(M.CHARBON, T.PUR, q=2),
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=2),
        FonderieAvancee(R.LINGOT_ACIER, q=6),
        poutre_to_acier := Constructeur(R.POUTRE_ACIER, q=4),
        ForeuseMK2(M.CALCAIRE, T.NORMAL, q=2),
        beton_to_acier := Constructeur(R.BETON, q=6),
    ],
)


poutre_to_acier.to(assembleuse_poutre)
beton_to_acier.to(assembleuse_poutre)


base.add_all_connected(
    "vis",
    [
        ForeuseMK2(M.MINERAI_DE_FER, T.IMPUR, q=2),
        Fonderie(R.LINGOT_FER, q=4),
        Constructeur(R.TIGE, q=8),
        vis_to_main := Constructeur(R.VIS, q=12),
    ],
)
# vis_to_main


base.add_all_connected(
    "moteur",
    [
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=1),
        Fonderie(R.LINGOT_FER, q=4),
        Constructeur(R.TIGE, q=8),
        Constructeur(R.VIS, q=6),
        Assembleuse(R.ROTOR, q=3),
    ],
)


base.add_all_connected(
    "fer main",
    [
        ForeuseMK2(M.MINERAI_DE_FER, T.PUR, q=1),
        Fonderie(R.LINGOT_FER, q=8),
        Constructeur(R.PLAQUE, q=4),
        Constructeur(R.TIGE, q=8),
        Constructeur(R.VIS, q=4),
        Assembleuse(R.PLAQUE_DE_FER_RENFORCEE, q=3),
        Assembleuse(R.CADRE_MODULAIRE, q=4),
        cadre_mod_lourd := Faconneuse(R.CADRE_MODULAIRE_LOURD, q=2),
    ],
)

toyau_acier.to(cadre_mod_lourd)
assembleuse_poutre.to(cadre_mod_lourd)
vis_to_main.to(cadre_mod_lourd)


base.add_all_connected(
    "cadre modulaire",
    [
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=1),
        ForeuseMK2(M.MINERAI_DE_FER, T.IMPUR, q=1),
        Fonderie(R.LINGOT_FER, q=6),
        Constructeur(R.PLAQUE, q=3),
        Constructeur(R.TIGE, q=5),
        Constructeur(R.VIS, q=3),
        Assembleuse(R.PLAQUE_DE_FER_RENFORCEE, q=3),
        Assembleuse(R.CADRE_MODULAIRE, q=3),
    ],
)


base.add_all_connected(
    "fer normal",
    [
        ForeuseMK1(M.MINERAI_DE_FER, T.NORMAL, q=1),
        Fonderie(R.LINGOT_FER, q=2),
        Constructeur(R.TIGE, q=2),
        Constructeur(R.PLAQUE,
                      q=1),
        Constructeur(R.VIS, q=1.5),
        a := Assembleuse(R.PLAQUE_DE_FER_RENFORCEE, q=1),
        Assembleuse(R.CADRE_MODULAIRE, q=1),
    ],
)

base.add_all_connected(
    "fer impur",
    [
        ForeuseMK1(M.MINERAI_DE_FER, T.IMPUR, q=1),
        Fonderie(R.LINGOT_FER, q=1),
        c := Constructeur(R.PLAQUE, q=1),
    ],
)

c.to(a)


base.compute()
base.rapport()
plotter(base, Path.cwd() / "output.txt")
# then dot -Tsvg output.txt > output.svg
