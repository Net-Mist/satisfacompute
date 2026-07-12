from pathlib import Path

from satisfactory.base import Base
from satisfactory.domain import MaterialName, MaterialType, RecipeName
from satisfactory.plotter import plotter
from satisfactory.specific_buildings import Assembleuse, Constructeur, Fonderie, FonderieAvancee, ForeuseMK1, ForeuseMK2, GenerateurCharbon, PompeEau

M = MaterialName
T = MaterialType
R = RecipeName

base = Base("Everything")

base.add_all_connected(
    "fer main",
    [
        ForeuseMK2(M.MINERAI_DE_FER, T.PUR, q=1),
        Fonderie(R.LINGOT_FER, q=8),
        Constructeur(R.PLAQUE, q=2),
        Constructeur(R.TIGE, q=4),
        Constructeur(R.VIS, q=2),
        Assembleuse(R.PLAQUE_DE_FER_RENFORCEE, q=1),



    ]
)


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


    ]
)

base.add_all_connected(
    "acier desert",
    [
        ForeuseMK1(M.CHARBON, T.PUR, q=2),
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=2),
        FonderieAvancee(R.LINGOT_ACIER, q=6),
        Constructeur(R.POUTRE_ACIER, q=4),
        ForeuseMK2(M.CALCAIRE, T.NORMAL, q=1),
        Constructeur(R.BETON, q=3),

        # Constructeur(R.TUYAU_ACIER, q=2),
        # ForeuseMK1(M.MINERAI_DE_FER, T.NORMAL, q=1),
        # ForeuseMK1(M.CHARBON, T.NORMAL, q=1),
    ]
)

base.add_all_connected(
    "acier",
    [
        ForeuseMK2(M.CHARBON, T.NORMAL, q=1),
        ForeuseMK2(M.MINERAI_DE_FER, T.NORMAL, q=1),
        FonderieAvancee(R.LINGOT_ACIER, q=3),
        Constructeur(R.POUTRE_ACIER, q=1),
        Constructeur(R.TUYAU_ACIER, q=2),
        # ForeuseMK1(M.MINERAI_DE_FER, T.NORMAL, q=1),
        # ForeuseMK1(M.CHARBON, T.NORMAL, q=1),
    ]
)

base.add_all_connected(
    "fer normal",
    [
        ForeuseMK1(M.MINERAI_DE_FER, T.NORMAL, q=1),
        Fonderie(R.LINGOT_FER, q=2),
        Constructeur(R.TIGE, q=2),
        Constructeur(R.PLAQUE, q=1),
        Constructeur(R.VIS, q=1.5),
        a := Assembleuse(R.PLAQUE_DE_FER_RENFORCEE, q=1),
        Assembleuse(R.CADRE_MODULAIRE, q=1),
    ])

base.add_all_connected(
    "fer impur",
    [
        ForeuseMK1(M.MINERAI_DE_FER, T.IMPUR, q=1),
        Fonderie(R.LINGOT_FER, q=1),
        c := Constructeur(R.PLAQUE, q=1),

    ],
)

c.to(a)

base.add_all_connected(
    "energie",
    [
        ForeuseMK2(M.CHARBON, T.IMPUR, q=2),
        ForeuseMK2(M.CHARBON, T.NORMAL, q=1),
        PompeEau(q=6),
        GenerateurCharbon(R.BRULE_CHARBON, q=16),
    ]
)



base.compute()
base.rapport()
plotter(base, Path.cwd() / "output.txt")
# then dot -Tsvg output.txt > output.svg