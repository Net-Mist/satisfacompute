use std::collections::HashMap;

use crate::models::{
    building_name::BuildingName,
    manager::{BuildingData, BuildingManager},
    material_name::MaterialName,
    recipe_name::RecipeName,
};

use anyhow::{Context, Result};

pub struct BuildingManagerBuilder {
    last_building: Option<BuildingName>,
    last_recipe: Option<RecipeName>,
    data: HashMap<BuildingName, BuildingData>,
}

impl BuildingManagerBuilder {
    pub fn new() -> Self {
        BuildingManagerBuilder {
            last_building: None,
            last_recipe: None,
            data: HashMap::new(),
        }
    }

    pub fn add_building(&mut self, building: BuildingName, energy_consumption: f32) {
        self.last_building = Some(building);
        self.data
            .insert(building, BuildingData::new(energy_consumption));
    }

    pub fn add_recipe(&mut self, recipe: RecipeName) -> Result<()> {
        self.last_recipe = Some(recipe);
        self.data
            .get_mut(&self.last_building.context("No last building")?)
            .context("no entry in data hashmap")?
            .recipes
            .insert(recipe, Default::default());
        Ok(())
    }

    pub fn add_input(&mut self, material: MaterialName, quantity: f32) -> Result<()> {
        let recipe_name = self.last_recipe.context("No last recipe")?;
        self.data
            .get_mut(&self.last_building.context("No last building")?)
            .context("no entry in data hashmap")?
            .recipes
            .get_mut(&recipe_name)
            .context("no entry in recipes hashmap")?
            .inputs
            .insert(material, quantity);
        Ok(())
    }

    pub fn add_output(&mut self, material: MaterialName, quantity: f32) -> Result<()> {
        let recipe_name = self.last_recipe.context("No last recipe").unwrap();
        self.data
            .get_mut(&self.last_building.context("No last building").unwrap())
            .context("no entry in data hashmap")?
            .recipes
            .get_mut(&recipe_name)
            .context("no entry in recipes hashmap")?
            .outputs
            .insert(material, quantity);
        Ok(())
    }

    pub fn build(self) -> BuildingManager {
        BuildingManager {
            buildings: self.data,
        }
    }
}
