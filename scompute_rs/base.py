import scompute_rs
from lib import *

m = scompute_rs.SCompute()

# Cadre modulaire
def cm():
    m.add_all_connected(
        [
            m.add_source(foreuse_mk1, m_minerai_de_fer, normal, 2),
            m.add_building(fonderie, lingot_fer, 4),
            m.add_building(constructeur, vis_en_fonte, 2),
            m.add_building(constructeur, plaque, 1),
            m.add_building(constructeur, tige, 2),
            m.add_building(assembleuse, plaque_de_fer_renforcee, 1),
            m.add_building(assembleuse, cadre_modulaire, 2),

        ]
    )


def base_acier():
    m.add_all_connected(
        [
            m.add_source(foreuse_mk2, m_charbon, pur, 1),
            m.add_source(foreuse_mk2, m_minerai_de_fer, normal, 2),
            m.add_building(fonderie_avancee, lingot_acier, 5 + 1/3),
            m.add_building(constructeur, poutre_acier, 3),
            m.add_building(constructeur, tuyau_acier, 2),

            m.add_source(foreuse_mk2, m_minerai_de_cuivre, normal, 2),
            m.add_building(fonderie, lingot_cuivre, 8),
            m.add_building(constructeur, fil_electrique, 16),
            m.add_building(constructeur, cable, 6),
            m.add_building(assembleuse, stator, 3),
        ]
    )

def energie():
    m.add_all_connected(
        [
            m.add_source(foreuse_mk2, m_charbon, normal, 2),
            m.add_source(pompe_eau, m_eau, impur, 6),
            m.add_building(generateur_charbon, brule_charbon, 16),
        ]
    )

def base_principale():
    global b
    m.add_all_connected(
        [
            m.add_source(foreuse_mk2, m_minerai_de_fer, normal, 3),
            m.add_building(fonderie, lingot_fer, 12),

            m.add_building(constructeur, tige, 5),
            m.add_building(constructeur, plaque, 3),

            m.add_building(constructeur, plaque, 1.5),
            b := m.add_building(constructeur, vis_en_fonte, 6),

            m.add_building(constructeur, vis_en_fonte, 6),
            
            m.add_building(assembleuse, plaque_de_fer_renforcee, 3),
            m.add_building(assembleuse, rotor, 4),
        ]
    )

def base_cube():
    m.add_all_connected(
        [
            m.add_source(foreuse_mk2, m_minerai_de_fer, normal, 2),
            m.add_building(fonderie, lingot_fer, 4),

            m.add_building(constructeur, tige, 3),
            m.add_building(constructeur, plaque, 5),

            m.add_building(constructeur, vis_en_fonte, 3.6),
            # m.add_building(constructeur, plaque, 1.5),

            # m.add_building(constructeur, vis_en_fonte, 6),
            
            m.add_building(assembleuse, plaque_de_fer_renforcee, 3),
            m.add_building(assembleuse, cadre_modulaire, 4),
        ]
    )

def base_rotor_1():
    m.add_all_connected(
        [
            m.add_source(foreuse_mk2, m_minerai_de_fer, impur, 2),
            m.add_building(fonderie, lingot_fer, 4),

            m.add_building(constructeur, vis_en_fonte, 5),
            m.add_building(constructeur, tige, 3),

            m.add_building(assembleuse, rotor, 3),
        ]
    )

def base_petrol_1():
    m.add_all_connected(
        [
            m.add_source(pompe_a_petrole, m_petrole_brut, pur, 1),
            m.add_building(raffinerie, plastique, 2),
            m.add_building(raffinerie, caoutchouc, 2),
            m.add_building(raffinerie, carburant_residuel, 2),
        ]
    )

# cm()
# base_acier()
# base_cube()
# energie()
# base_principale()

base_petrol_1()

a = m.resolve()

# out = a[b]
for out in a:
    print("available_ressources", out[0])
    # print("consumed_ressources", out[1])
    # print("created_ressources", out[2])
    # print("defined_factor", out[3])
    print("real_factor", out[4])

# for building in a:
#     print(building)

# print(c.to_str())


# def base_acier() -> tuple[Base, Building]:
#     base = Base("base acier")
#     base.add_all_connected(
#         "",
#         [
#             ForeuseMK2(Material.MINERAI_DE_FER, MaterialType.PUR, q=2),
#             ForeuseMK2(Material.CHARBON, MaterialType.PUR, q=2),
#             # poutre
#             FonderieAvancee(Recipe.LINGOT_ACIER, q=6),
#             Constructeur(Recipe.POUTRE_ACIER, q=4.5),
#             # tuyau
#             FonderieAvancee(Recipe.LINGOT_ACIER, q=4.666666),
#             Constructeur(Recipe.TUYAU_ACIER, q=7),
#             ForeuseMK2(Material.CALCAIRE, MaterialType.NORMAL, q=1),  # a vérifier
#             Constructeur(Recipe.BETON, q=2.66666666),
#             Assembleuse(Recipe.POUTRE_BETON_ARME, q=2),
#             ForeuseMK2(Material.MINERAI_DE_CUIVRE, MaterialType.PUR, q=1),
#             Fonderie(Recipe.LINGOT_CUIVRE, q=4),
#             Constructeur(Recipe.FIL_ELECTRIQUE, q=5),
#             Assembleuse(Recipe.STATOR, q=3.75),
#             # base.add_import(Material.ROTOR, q=100)
#             a := Assembleuse(Recipe.MOTEUR, q=1.75),
#             cml := Faconneuse(Recipe.CADRE_MODULAIRE_LOURD),
#         ],
#     )
#     base.add_all_connected(
#         "vis",
#         [
#             ForeuseMK2(Material.MINERAI_DE_FER, material_type=MaterialType.NORMAL, q=2),
#             Fonderie(Recipe.LINGOT_FER, q=8),
#             Constructeur(Recipe.TIGE, q=9),
#             vis := Constructeur(Recipe.VIS, q=6),
#         ],
#     )
#     vis.to(cml)

#     return base, a, cml