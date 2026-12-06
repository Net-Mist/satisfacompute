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

        # CI
        ForeuseMK3(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1, clock_speed=200),
        Fonderie(R.LINGOT_CUIVRE, q=16),
        Constructeur(R.TOLE_CUIVRE, q=16),
        # Constructeur(R.FIL_ELECTRIQUE, q=8),
        # Constructeur(R.CABLE, q=4),
        Assembleuse(R.CIRCUIT_IMPRIME, q=10),
        Faconneuse(R.CONNECTEUR_HAUTE_VITESSE, q=2),
        Faconneuse(R.ORDINATEUR, q=3),
        Faconneuse(R.SUPERORDINATEUR, q=1),
    ],
)


base.add_all_connected(
    "petrol",
    [
        PompePetrole(T.IMPUR, q=2, clock_speed=250),
        PompePetrole(T.NORMAL, q=1, clock_speed=250),
        Raffinerie(R.CAOUTCHOUC, q=8),
        plastique := Raffinerie(R.PLASTIQUE, q=8),
        # Raffinerie(R.CARBURANT_RESIDUEL, q=3),
        Constructeur(R.BIDON_VIDE, q=0.5),
        Packageur(R.RESIDUS_PETROLE_LOURD_CONDITIONNE, q=1),

        Raffinerie(R.COKE_DE_PETROLE, q=5),
    ],
)

base.add_all_connected(
    "Bauxite",
    [
        ForeuseMK3(M.BAUXITE, T.PUR, q=1, clock_speed=250),
        ForeuseMK3(M.BAUXITE, T.NORMAL, q=1, clock_speed=250),

        ForeuseMK3(M.CHARBON, T.PUR, q=1, clock_speed=250),
        ForeuseMK3(M.CHARBON, T.NORMAL, q=1, clock_speed=250),

        # PompeEau: on a besoin de 2700 - 120 * 7.5 = 1800 eau,
        # so 15 pompes à eau suffisent
        PompeEau(q=23),

        Raffinerie(R.SOLUTION_ALUMINE, q=15),
        Raffinerie(R.REBUTS_ALIMINIUM, q=8),
        # genère 390 eau

        # ForeuseMK3(M.BAUXITE, T.NORMAL, q=1),
        ForeuseMK3(M.QUARTZ_BRUT, T.NORMAL, q=1, clock_speed=200),
        Constructeur(R.SILICE, q=20),

        FonderieAvancee(R.LINGOT_ALUMINIUM, q=16),

        ForeuseMK3(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1, clock_speed=200),
        Fonderie(R.LINGOT_CUIVRE, q=16),
        Assembleuse(R.TOLE_ALIMINIUM, q=12),
        Constructeur(R.BOITIERS_EN_ALUMINIUM, q=5),

        Constructeur(R.TOLE_CUIVRE, q=15),
        Assembleuse(R.DISSIPATEUR_CHALEUR, q=6),

        Constructeur(R.RESERVOIR_VIDE, q=1),
    ],
)

base.add_all_connected(
    "acier",
    [
        ForeuseMK3(M.CHARBON, T.NORMAL, q=1, clock_speed=250),
        ForeuseMK3(M.MINERAI_DE_FER, T.NORMAL, q=1, clock_speed=250),
        FonderieAvancee(R.LINGOT_ACIER, q=14),
        poutre_acier := Constructeur(R.POUTRE_ACIER, q=1),
        toyau_acier := Constructeur(R.TUYAU_ACIER, q=18),
        # ForeuseMK1(M.MINERAI_DE_FER, T.NORMAL, q=1),
        # ForeuseMK1(M.CHARBON, T.NORMAL, q=1),
        ForeuseMK3(M.MINERAI_DE_CATERIUM, T.PUR, q=1, clock_speed=162.5),
        Fonderie(R.LINGOT_CATERIUM, q=18),
        Constructeur(R.FILACTIF, q=17),
        stator := Assembleuse(R.STATOR_EN_FILACTIF, q=2),
        assembleuse_poutre := Assembleuse(R.POUTRE_BETON_ARME, q=2),

        ForeuseMK3(M.MINERAI_DE_CUIVRE, T.NORMAL, q=1),
        Fonderie(R.LINGOT_CUIVRE, q=8),
        Constructeur(R.TOLE_CUIVRE, q=14),

        controleur_ia := Assembleuse(R.CONTROLEUR_IA, q=6),
        tige_controle_elec := Assembleuse(R.TIGE_CONTROLE_ELECTROMAGNETIQUE, q=6),

    ],
)

base.add_all_connected(
    "nucléaire",
    [

        # 1 centrale : 0.2 barre uranium / min

        # 1 centrale plutonium : 
        #  2.5 GW
        #  0.1 barre de plutonium / min
        #  1 déchets de plutonium / min


        # 6 centrale uranium:
        #  6 * 10 déchets d'uranium / min

        # 30 granulés de plutonium = 25 déchet + 100 uranium non fissile
        # 15 déchet -> 20 uranium non fissible
        # donc : 30 granulés = 25 + 100*15/20 = 100 déchet
        # 1/4 déchets partent en granulés
        # 3/4 partent en uranium non fissible

        # actuellement : 60 déchets / min => 45 en u. non fissible, 15 en granulés

        # n_granulé = 15*30/25 = 18 granulés / min
        # n_cellule_pluto = 18 / 2 = 9 cellules de plutonium / min
        # n_barre_plutonium = 9 / 30 = 0.3 barre de plutonium / min

        ForeuseMK3(M.SOUFRE, T.PUR, q=1),
        PompeEau(q=4),
        ForeuseMK3(M.URANIUM, T.IMPUR, q=1, clock_speed=250),

        # need 240 but 60 are produced => 180 => 4 raf
        Raffinerie(R.ACIDE_SULFURIQUE, q=5),

        ForeuseMK3(M.CALCAIRE, T.NORMAL, q=1, clock_speed=250),
        Constructeur(R.BETON, q=14),

        Melangeur(R.CELLULE_URANIUM, q=6),



        barre_uranium := Faconneuse(R.BARRE_URANIUM, q=7),

        # azote : 37.5 * 2 + 300 + 120 = 495

        # dechet uranium : 30/min (10 par centrale)
        # 1 melangeur : azote + eau + plaque de fer =>  acide nitrique
        # 1 melangeur pour uranium non fissile (manque silice)
        # granulées de plutonium accélérateur de particules
        # + beton => cellule de plutonium encastré


    ]
)

tige_controle_elec.to(barre_uranium)
assembleuse_poutre.to(barre_uranium)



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


base_as = Base("ascenseur")


base_as.add_all_connected(
    "poudre de cuivre loin",
    [
        # pate nucléaire : 100
        # accélérateur de particules : 200 poudre cuivre + 1 cube de conversion de pression
        # assembleuse : 1 cadre modulaire fusionné + 2 unité controle radio
        # constructeur : 30 lingo cuivre => 5 poudre

        # 120000
        # normal : 120000 / 240  = 500 minutes
        ForeuseMK3(M.MINERAI_DE_CUIVRE, T.PUR, q=1, clock_speed=162.5),
        Fonderie(R.LINGOT_CUIVRE, q=26),
        Constructeur(R.POUDRE_CUIVRE, q=2.6),

    ]
)

# TODO 
base_as.add_all_connected(
    "poudre de cuivre moins loin",
    [
        ForeuseMK3(M.MINERAI_DE_CUIVRE, T.PUR, q=1, clock_speed=162.5),
        Fonderie(R.LINGOT_CUIVRE, q=26),
        Constructeur(R.POUDRE_CUIVRE, q=2.6),

    ]
)

base_as.add_all_connected(
    "moteur a distorsion balistique",
    [
        # 200 moteur a distorsion balistique
        # avec summersloop => 100
        #   100 fusée a propulsion thermique (30)
        #   500 cellule de singularité
        #   200 scillateur de superposition (OK)
        #   4000 cristal de matière noire

        # 500 cellule de singularité
        # avec summersloop => 250
        #   25 pate nucléaire (OK)
        #   250 * 20 = 5 000 cristal mat noire
        #   25 000 plaque de fer
        #   50 000 beton

        # 100 fusée OK
        #   100 cadre modulaire fusionné OK
        #   100 turbomoteur OK
        #   100 * 5 /2 = 250 moteur modulaire OK
        #   100 * 3 = 300 systeme de refroidissement OK

        # 250 moteur modulaire: OK
        # 250 * 2 = 500 moteurs OK
        # 250 * 2 = 500 placage intel OK
        # 250 * 15 = 3750 caoutchouc OK

        # 500 placage intel OK
        # 500 plaque de fer renforcée
        # 500 rotor

        ### OLD

        # 250 fusée
        # 250 cadre modulaire fusionné
        # 250 turbomoteur
        # 250 * 5 /2 = 625 moteur modulaire
        # 250 * 3 = 750 systeme de refroidissement

        # moteur modulaire:
        # 625 * 2 moteurs
        # 625 * 2 = 1250 placage intel
        # 625 * 15 = 9375 caoutchouc

        # 1250 placage intel
        # 1250 plaque de fer renforcée
        # 1250 rotor
    ], 
)


base_as.add_all_connected(
    "scuptrice biochimique",
    [
        # 1000 scuptrice biochimique
        # 250 systeme de directeur d'assemblage
        # 20 000 trigon en ficsite
        # eau



        # 500 systeme de directeur d'assamblage
        # 500 * 2 = 1000 unité de controle adaptative
        # 500 superordinateur

        # 1000 unité de controle adaptative
        # 1000 * 5 = 5000 cablage automatisé
        # 1000 * 5 = 5000 circuit imprimé
        # 1000 cadre modulaire lourd
        # 1000 * 2 = 2000 ordinateur
        
        # 5000 cablage automatisé
        # 5000 stator
        # 5000 * 20 = 100 000 cable
    ], 
)


base_as.add_all_connected(
    "Server d'expansion d'IA",
    [
        # 256 server d'expansion d'IA
        # 256 générateur de champ magnétique
        #    256 tige de controle electromagnetique
        #    256 * 2 / 5 = 1022.4 structure polyvalente
        #       1022.4 / 2 = 512 cadre modulaire
        #       512 * 6 = 3 000 poutre en acier
        # 256 proco neuro quantique
        # 256 oscillateur de superposition

        # 500 générateur de champ magnétique
        # 500 * 2 = 1000 tige de controle electromagnétique
        # 500 * 5 = 2500 structure polyvalente

        # 2500 structure polyvalente
        # 2500 / 2 = 1250 cadre modulaire
        # 2500 * 6 = 15 000 poutre en acier

        # 40 4 118 86
        # 83 116 126 100
        # 104 176 154 100
        # 138 314 166 100
        # 190 464 248

        # reste 310 systeme de directeur d'assamblage (2/minutes)
        # 310 * 2 = 620 unité de controle adaptative
    ], 
)


base.add_sub_base(base_as)

base.compute()
base.rapport()
plotter(base, Path.cwd() / "output.txt")
# then dot -Tsvg output.txt > output.svg
