use pyo3::prelude::*;

#[pyclass(eq, eq_int)]
#[derive(PartialEq, Debug, Clone, Copy)]
pub enum MaterialType {
    PUR = 120,
    NORMAL = 60,
    IMPUR = 30,
}

#[pymethods]
impl MaterialType {
    pub fn to_str(&self) -> String {
        match self {
            MaterialType::PUR => "Pur",
            MaterialType::NORMAL => "Normal",
            MaterialType::IMPUR => "Impur",
        }
        .to_string()
    }
}
