use anyhow::{Context, Result};
use pyo3::pyclass;
use std::collections::HashMap;

use super::{building_name::BuildingName, material_name::MaterialName, recipe_name::RecipeName};

#[derive(PartialEq, Debug, Default)]
pub struct RecipeData {
    pub inputs: HashMap<MaterialName, f32>,
    pub outputs: HashMap<MaterialName, f32>,
}

#[derive(PartialEq, Debug, Default)]
pub struct BuildingData {
    pub energy_consumption: f32,
    pub recipes: HashMap<RecipeName, RecipeData>,
}

impl BuildingData {
    pub fn new(energy_consumption: f32) -> Self {
        BuildingData {
            energy_consumption,
            recipes: HashMap::new(),
        }
    }
}

#[pyclass]
#[derive(PartialEq)]
pub struct BuildingManager {
    pub buildings: HashMap<BuildingName, BuildingData>,
}

impl BuildingManager {
    pub fn get_output_quantity(
        &self,
        building: &BuildingName,
        recipe: &RecipeName,
    ) -> Result<&HashMap<MaterialName, f32>> {
        Ok(&self
            .buildings
            .get(building)
            .context("no such building")?
            .recipes
            .get(recipe)
            .context("no such recipe")?
            .outputs)
    }

    pub fn get_output_materials(
        &self,
        building: &BuildingName,
        recipe: &RecipeName,
    ) -> Result<Vec<MaterialName>> {
        Ok(self
            .get_output_quantity(building, recipe)?
            .keys()
            .map(|v| *v)
            .collect::<Vec<_>>())
    }

    pub fn get_input_quantity(
        &self,
        building: &BuildingName,
        recipe: &RecipeName,
    ) -> Result<&HashMap<MaterialName, f32>> {
        Ok(&self
            .buildings
            .get(building)
            .context("no such building")?
            .recipes
            .get(recipe)
            .context("no such recipe")?
            .inputs)
    }

    pub fn get_input_material(
        &self,
        building: &BuildingName,
        recipe: &RecipeName,
    ) -> Result<Vec<MaterialName>> {
        Ok(self
            .get_input_quantity(building, recipe)?
            .keys()
            .map(|v| *v)
            .collect::<Vec<_>>())
    }
}
