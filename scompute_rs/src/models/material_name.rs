use pyo3::prelude::*;

use crate::utils::to_string;

#[pyclass(eq, eq_int)]
#[derive(PartialEq, Eq, Debug, Clone, Copy, Hash)]
pub enum MaterialName {
    MineraiDeFer,
    MineraiDeCuivre,
    MineraiDeCaterium,
    QuartzBrut,
    CristalDeQuartz,
    Filactif,
    ControleurIA,
    Silice,
    Charbon,
    LingotAcier,
    LingotCuivre,
    LingotFer,
    LingotCaterium,
    PoutreAcier,
    TuyauAcier,
    Calcaire,
    Beton,
    PoutreBetonArme,
    FilElectrique,
    Stator,
    Moteur,
    Rotor,
    Eau,
    Plaque,
    PlaqueDeFerRenforcee,
    CadreModulaire,
    Tige,
    Vis,
    CadreModulaireLourd,
    CircuitImprime,
    ToleCuivre,
    PetroleBrut,
    Caoutchouc,
    ResidusDePetroleLourd,
    Plastique,
    CokeDePetrole,
    Ordinateur,
    Cable,
    Carburant,
    BidonVide,
    CarburantConditionne,
    ConnecteurHauteVitesse,
}

#[pymethods]
impl MaterialName {
    pub fn to_str(&self) -> String {
        to_string(&format!("{:?}", self))
    }
}
