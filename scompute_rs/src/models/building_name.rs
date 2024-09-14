use pyo3::prelude::*;

#[pyclass(eq, eq_int)]
#[derive(PartialEq, Eq, Debug, Clone, Copy, Hash)]
pub enum BuildingName {
    Assembleuse,
    Constructeur,
    Faconneuse,
    Fonderie,
    FonderieAvancee,
    ForeuseMk1,
    ForeuseMk2,
    GenerateurCarburant,
    GenerateurCharbon,
    Packageur,
    PompeAPetrole,
    PompeEau,
    Raffinerie,
}

#[pymethods]
impl BuildingName {
    pub fn to_str(&self) -> String {
        match self {
            BuildingName::Assembleuse => "Assembleuse",
            BuildingName::Constructeur => "Constructeur",
            BuildingName::Faconneuse => "Faconneuse",
            BuildingName::Fonderie => "Fonderie",
            BuildingName::FonderieAvancee => "Fonderie avancée",
            BuildingName::ForeuseMk1 => "Foreuse Mk1",
            BuildingName::ForeuseMk2 => "Foreuse Mk2",
            BuildingName::GenerateurCarburant => "Générateur à carburant",
            BuildingName::GenerateurCharbon => "Générateur à charbon",
            BuildingName::Packageur => "Packageur",
            BuildingName::PompeAPetrole => "Pompe à pétrole",
            BuildingName::PompeEau => "Pompe à eau",
            BuildingName::Raffinerie => "Raffinerie",
        }
        .to_string()
    }
}
