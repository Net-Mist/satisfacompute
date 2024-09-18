use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};

use anyhow::{Context, Result};
use models::building_name::BuildingName;
use models::manager::BuildingManager;
use models::material_name::MaterialName;
use models::material_type::MaterialType;
use models::recipe_name::RecipeName;
use pyo3::prelude::*;
use services::building_manager_builder::BuildingManagerBuilder;
use services::solver::{create_all_building_status, process_sources_buildings};
mod models;
mod services;
mod utils;

fn create_building_manager() -> Result<BuildingManager> {
    let mut b = BuildingManagerBuilder::new();
    b.add_building(BuildingName::ForeuseMk1, 5.);
    b.add_building(BuildingName::ForeuseMk2, 12.);
    b.add_building(BuildingName::PompeEau, 20.);
    b.add_building(BuildingName::PompeAPetrole, 40.);
    b.add_building(BuildingName::GenerateurCharbon, -75.);
    b.add_recipe(RecipeName::BruleCharbon)?;
    b.add_input(MaterialName::Charbon, 15.)?;
    b.add_input(MaterialName::Eau, 45.)?;
    b.add_recipe(RecipeName::BruleCokePetrole)?;
    b.add_input(MaterialName::CokeDePetrole, 25.)?;
    b.add_input(MaterialName::Eau, 45.)?;
    b.add_building(BuildingName::GenerateurCarburant, -150.);
    b.add_recipe(RecipeName::BruleCarburant)?;
    b.add_input(MaterialName::Carburant, 12.)?;
    b.add_building(BuildingName::FonderieAvancee, 16.);
    b.add_recipe(RecipeName::LingotAcier)?;
    b.add_input(MaterialName::MineraiDeFer, 45.)?;
    b.add_input(MaterialName::Charbon, 45.)?;
    b.add_output(MaterialName::LingotAcier, 45.)?;
    b.add_building(BuildingName::Fonderie, 4.);
    b.add_recipe(RecipeName::LingotCuivre)?;
    b.add_input(MaterialName::MineraiDeCuivre, 30.)?;
    b.add_output(MaterialName::LingotCuivre, 30.)?;
    b.add_recipe(RecipeName::LingotFer)?;
    b.add_input(MaterialName::MineraiDeFer, 30.)?;
    b.add_output(MaterialName::LingotFer, 30.)?;
    b.add_recipe(RecipeName::LingotCaterium)?;
    b.add_input(MaterialName::MineraiDeCaterium, 45.)?;
    b.add_output(MaterialName::LingotCaterium, 15.)?;

    // constructeur
    b.add_building(BuildingName::Constructeur, 4.);
    b.add_recipe(RecipeName::VisEnFonte)?;
    b.add_input(MaterialName::LingotFer, 12.5)?;
    b.add_output(MaterialName::Vis, 50.)?;
    b.add_recipe(RecipeName::PoutreAcier)?;
    b.add_input(MaterialName::LingotAcier, 60.)?;
    b.add_output(MaterialName::PoutreAcier, 15.)?;
    b.add_recipe(RecipeName::TuyauAcier)?;
    b.add_input(MaterialName::LingotAcier, 30.)?;
    b.add_output(MaterialName::TuyauAcier, 20.)?;

    b.add_recipe(RecipeName::FilElectrique)?;
    b.add_input(MaterialName::LingotCuivre, 15.)?;
    b.add_output(MaterialName::FilElectrique, 30.)?;
    b.add_recipe(RecipeName::Cable)?;
    b.add_input(MaterialName::FilElectrique, 60.)?;
    b.add_output(MaterialName::Cable, 30.)?;
    b.add_recipe(RecipeName::Plaque)?;
    b.add_input(MaterialName::LingotFer, 30.)?;
    b.add_output(MaterialName::Plaque, 20.)?;
    b.add_recipe(RecipeName::Tige)?;
    b.add_input(MaterialName::LingotFer, 15.)?;
    b.add_output(MaterialName::Tige, 15.)?;
    b.add_recipe(RecipeName::Vis)?;
    b.add_input(MaterialName::Tige, 10.)?;
    b.add_output(MaterialName::Vis, 40.)?;
    b.add_recipe(RecipeName::CristalDeQuartz)?;
    b.add_input(MaterialName::QuartzBrut, 37.5)?;
    b.add_output(MaterialName::CristalDeQuartz, 22.5)?;
    b.add_recipe(RecipeName::Silice)?;
    b.add_input(MaterialName::QuartzBrut, 22.5)?;
    b.add_output(MaterialName::Silice, 37.5)?;
    b.add_recipe(RecipeName::ToleCuivre)?;
    b.add_input(MaterialName::LingotCuivre, 20.)?;
    b.add_output(MaterialName::ToleCuivre, 10.)?;
    b.add_recipe(RecipeName::BidonVide)?;
    b.add_input(MaterialName::Plastique, 30.)?;
    b.add_output(MaterialName::BidonVide, 60.)?;
    b.add_recipe(RecipeName::Filactif)?;
    b.add_input(MaterialName::LingotCaterium, 12.)?;
    b.add_output(MaterialName::Filactif, 60.)?;

    b.add_building(BuildingName::Assembleuse, 15.);
    b.add_recipe(RecipeName::PoutreBetonArme)?;
    b.add_input(MaterialName::PoutreAcier, 24.)?;
    b.add_input(MaterialName::Beton, 30.)?;
    b.add_output(MaterialName::PoutreBetonArme, 6.)?;

    b.add_recipe(RecipeName::Stator)?;
    b.add_input(MaterialName::TuyauAcier, 15.)?;
    b.add_input(MaterialName::FilElectrique, 40.)?;
    b.add_output(MaterialName::Stator, 5.)?;

    b.add_recipe(RecipeName::Moteur)?;
    b.add_input(MaterialName::Stator, 10.)?;
    b.add_input(MaterialName::Rotor, 10.)?;
    b.add_output(MaterialName::Moteur, 5.)?;

    b.add_recipe(RecipeName::PlaqueDeFerRenforcee)?;
    b.add_input(MaterialName::Plaque, 30.)?;
    b.add_input(MaterialName::Vis, 60.)?;
    b.add_output(MaterialName::PlaqueDeFerRenforcee, 5.)?;

    b.add_recipe(RecipeName::CadreModulaire)?;
    b.add_input(MaterialName::PlaqueDeFerRenforcee, 3.)?;
    b.add_input(MaterialName::Tige, 12.)?;
    b.add_output(MaterialName::CadreModulaire, 2.)?;

    b.add_recipe(RecipeName::Rotor)?;
    b.add_input(MaterialName::Tige, 20.)?;
    b.add_input(MaterialName::Vis, 100.)?;
    b.add_output(MaterialName::Rotor, 4.)?;

    b.add_recipe(RecipeName::CircuitImprimeEnSilicium)?;
    b.add_input(MaterialName::ToleCuivre, 27.5)?;
    b.add_input(MaterialName::Silice, 11.)?;
    b.add_output(MaterialName::CircuitImprime, 12.5)?;
    b.add_recipe(RecipeName::ControleurIA)?;
    b.add_input(MaterialName::ToleCuivre, 25.)?;
    b.add_input(MaterialName::Filactif, 100.)?;
    b.add_output(MaterialName::ControleurIA, 5.)?;
    b.add_building(BuildingName::Faconneuse, 55.);
    b.add_recipe(RecipeName::CadreModulaireLourd)?;
    b.add_input(MaterialName::CadreModulaire, 10.)?;
    b.add_input(MaterialName::TuyauAcier, 30.)?;
    b.add_input(MaterialName::PoutreBetonArme, 10.)?;
    b.add_input(MaterialName::Vis, 200.)?;
    b.add_output(MaterialName::CadreModulaireLourd, 2.)?;
    b.add_recipe(RecipeName::Ordinateur)?;
    b.add_input(MaterialName::CircuitImprime, 25.)?;
    b.add_input(MaterialName::Cable, 22.5)?;
    b.add_input(MaterialName::Plastique, 45.)?;
    b.add_input(MaterialName::Vis, 130.)?;
    b.add_output(MaterialName::Ordinateur, 2.5)?;
    b.add_recipe(RecipeName::ConnecteurHauteVitesse)?;
    b.add_input(MaterialName::Filactif, 210.)?;
    b.add_input(MaterialName::Cable, 37.5)?;
    b.add_input(MaterialName::CircuitImprime, 3.75)?;
    b.add_output(MaterialName::ConnecteurHauteVitesse, 3.75)?;
    b.add_building(BuildingName::Raffinerie, 30.);
    b.add_recipe(RecipeName::Caoutchouc)?;
    b.add_input(MaterialName::PetroleBrut, 30.)?;
    b.add_output(MaterialName::Caoutchouc, 20.)?;
    b.add_output(MaterialName::ResidusDePetroleLourd, 20.)?;
    b.add_recipe(RecipeName::Plastique)?;
    b.add_input(MaterialName::PetroleBrut, 30.)?;
    b.add_output(MaterialName::Plastique, 20.)?;
    b.add_output(MaterialName::ResidusDePetroleLourd, 10.)?;
    b.add_recipe(RecipeName::CokeDePetrole)?;
    b.add_input(MaterialName::ResidusDePetroleLourd, 40.)?;
    b.add_output(MaterialName::CokeDePetrole, 120.)?;
    b.add_recipe(RecipeName::CarburantResiduel)?;
    b.add_input(MaterialName::ResidusDePetroleLourd, 60.)?;
    b.add_output(MaterialName::Carburant, 40.)?;
    b.add_building(BuildingName::Packageur, 10.);
    b.add_recipe(RecipeName::CarburantConditionne)?;
    b.add_input(MaterialName::BidonVide, 40.)?;
    b.add_input(MaterialName::Carburant, 40.)?;
    b.add_output(MaterialName::CarburantConditionne, 40.)?;
    Ok(b.build())
}

#[pyclass()]
pub struct SCompute {
    manager: BuildingManager,
    // memory arena for all building
    buildings: Vec<Building>,
    // clusters are groups of buildings, with a name
    clusters: Vec<(String, Vec<usize>)>,
    building_connections: Vec<(usize, usize)>,
}

#[pymethods]
impl SCompute {
    #[new]
    pub fn new() -> Result<Self> {
        Ok(SCompute {
            manager: create_building_manager()?,
            buildings: Vec::new(),
            clusters: Vec::new(),
            building_connections: Vec::new(),
        })
    }

    #[pyo3(signature = (building, material, material_type, quantity=1., clock_speed=100., label=None))]
    pub fn add_source(
        &mut self,
        building: BuildingName,
        material: MaterialName,
        material_type: MaterialType,
        quantity: f32,
        clock_speed: f32,
        label: Option<String>,
    ) -> usize {
        self.buildings.push(Building::BuildingRessourceExtractor(BuildingRessourceExtractor {
            building,
            material,
            material_type,
            label,
            clock_speed,
            quantity,
        }));
        self.buildings.len() - 1
    }

    #[pyo3(signature = (building, recipe, quantity=1., clock_speed=100., label=None))]
    pub fn add_building(
        &mut self,
        building: BuildingName,
        recipe: RecipeName,
        quantity: f32,
        clock_speed: f32,
        label: Option<String>,
    ) -> usize {
        self.buildings.push(Building::BuildingRecipe(BuildingRecipe {
            building,
            recipe,
            label,
            clock_speed,
            quantity,
        }));
        self.buildings.len() - 1
    }

    pub fn connect(&mut self, building1: usize, building2: usize) -> Result<()> {
        self.buildings.get(building1).context("No building of id {building1}")?;
        self.buildings.get(building2).context("No building of id {building2}")?;

        self.building_connections.push((building1, building2));

        Ok(())
    }

    #[pyo3(signature = (building_ids, cluster_name=None))]
    pub fn add_all_connected(
        &mut self,
        building_ids: Vec<usize>,
        cluster_name: Option<String>,
    ) -> Result<Vec<usize>> {
        // check that all buildings are defined
        for id in building_ids.iter() {
            self.buildings.get(*id).context("No building of id {id}")?;
        }
        // building j can recieved input from every building of id lower than j
        for i in 0..building_ids.len() {
            for j in (i + 1)..building_ids.len() {
                let b1 = &self.buildings[building_ids[i]];
                let b2 = &self.buildings[building_ids[j]];

                let inputs = b2.get_building_input(&self.manager)?;
                let outputs = b1.get_building_output(&self.manager)?;

                // if there is one material in common, then connect
                for input in inputs.iter() {
                    for output in outputs.iter() {
                        if input == output {
                            self.connect(building_ids[i], building_ids[j])?;
                        }
                    }
                }
            }
        }
        if let Some(name) = cluster_name {
            self.clusters.push((name, building_ids.clone()))
        }

        Ok(building_ids)
    }

    #[pyo3(signature = ())]
    pub fn resolve(
        &self,
    ) -> Result<
        Vec<(
            Vec<(MaterialName, f32)>,
            Vec<(MaterialName, f32)>,
            Vec<(MaterialName, f32)>,
            f32,
            f32,
        )>,
    > {
        let mut building_status = create_all_building_status(&self.buildings);
        let mut to_process = process_sources_buildings(self, &mut building_status);
        let mut next_to_process = BinaryHeap::new();

        while to_process.len() > 0 {
            for Reverse(id_to_process) in to_process.iter() {
                if building_status[*id_to_process].processed {
                    continue;
                }

                let building = self.buildings.get(*id_to_process).unwrap();
                match building {
                    Building::BuildingRessourceExtractor(_) => {
                        unreachable!()
                    }
                    Building::BuildingRecipe(building) => {
                        // check that all incoming building have been processed
                        if !self
                            .get_previous_building(*id_to_process)
                            .iter()
                            .all(|b| building_status[*b].processed)
                        {
                            continue;
                        }

                        let recipe_input = building.get_recipe_input(&self.manager)?;
                        let recipe_output = building.get_recipe_output(&self.manager)?;

                        // compute the number of ressources available
                        let available_ressources = self
                            .get_previous_building(*id_to_process)
                            .iter()
                            .map(|i| &building_status[*i].available_ressources)
                            .fold(HashMap::new(), |mut acc, r| {
                                for (material, quantity) in r {
                                    *acc.entry(material).or_insert(0.) += quantity;
                                }
                                acc
                            });

                        // compute real factor
                        let mut factor = building_status[*id_to_process].defined_factor;

                        for (material_name, quantity) in recipe_input {
                            let required = factor * quantity;
                            let available = available_ressources.get(material_name).unwrap_or(&0.0);
                            if *available < required {
                                println!(
                                    "missing {:?}. {available} available, required {required}",
                                    material_name
                                );
                                factor = *available / quantity;
                            }
                        }

                        let mut_status = building_status.get_mut(*id_to_process).unwrap();
                        mut_status.real_factor = factor;

                        // compute generated ressources
                        for (material_name, quantity) in recipe_output {
                            mut_status
                                .available_ressources
                                .insert(material_name.clone(), factor * quantity);
                            mut_status
                                .created_ressources
                                .insert(material_name.clone(), factor * quantity);
                        }

                        // compute consumed ressources
                        for (material_name, quantity) in recipe_input {
                            let mut to_consume = factor * quantity;
                            building_status
                                .get_mut(*id_to_process)
                                .unwrap()
                                .consumed_ressources
                                .insert(material_name.clone(), to_consume);
                            for b in self.get_previous_building(*id_to_process) {
                                let d = building_status.get_mut(b).unwrap();
                                to_consume = d.consume(material_name.clone(), to_consume);
                            }
                            if to_consume > 0. {
                                println!(
                                    "Error: to_consume > 0. {:?} not available",
                                    material_name
                                );
                            }
                        }

                        // find connected building and add the to next_to_process
                        for b in self.get_next_building(*id_to_process) {
                            next_to_process.push(Reverse(b))
                        }
                    }
                }
                building_status.get_mut(*id_to_process).unwrap().processed = true;
            }
            to_process = next_to_process;
            next_to_process = BinaryHeap::new();
        }

        Ok(building_status
            .into_iter()
            .map(|b| {
                (
                    b.available_ressources.into_iter().collect(),
                    b.consumed_ressources.into_iter().collect(),
                    b.created_ressources.into_iter().collect(),
                    b.defined_factor,
                    b.real_factor,
                )
            })
            .collect())
    }
}

// Rust helper, not exported to Python
impl SCompute {
    pub fn get_next_building(&self, building_id: usize) -> Vec<usize> {
        self.building_connections
            .iter()
            .filter(|(current, _)| *current == building_id)
            .map(|(_, next)| *next)
            .collect()
    }

    pub fn get_previous_building(&self, building_id: usize) -> Vec<usize> {
        self.building_connections
            .iter()
            .filter(|(_, current)| *current == building_id)
            .map(|(previous, _)| *previous)
            .collect()
    }
}

/// model a building with Recipe
#[pyclass()]
#[derive(PartialEq, Debug, Clone)]
pub struct BuildingRecipe {
    pub building: BuildingName,
    pub recipe: RecipeName,
    pub label: Option<String>,
    pub clock_speed: f32,
    pub quantity: f32,
}

impl BuildingRecipe {
    pub fn get_recipe_input<'a>(
        &'a self,
        manager: &'a BuildingManager,
    ) -> Result<&'a HashMap<MaterialName, f32>> {
        manager.get_input_quantity(&self.building, &self.recipe)
    }
    pub fn get_recipe_output<'a>(
        &'a self,
        manager: &'a BuildingManager,
    ) -> Result<&'a HashMap<MaterialName, f32>> {
        manager.get_output_quantity(&self.building, &self.recipe)
    }
}

#[pyclass()]
#[derive(PartialEq, Debug, Clone)]
pub struct BuildingRessourceExtractor {
    pub building: BuildingName,
    pub material: MaterialName,
    pub material_type: MaterialType,
    pub label: Option<String>,
    pub clock_speed: f32,
    pub quantity: f32,
}

impl BuildingRessourceExtractor {
    pub fn get_output_ressources(&self) -> (MaterialName, f32) {
        let factor = if self.clock_speed == 100.0 {
            self.quantity
        } else {
            self.clock_speed / 100 as f32 * self.quantity
        };

        let base_q = match self.building {
            BuildingName::ForeuseMk1 => 30.,
            BuildingName::ForeuseMk2 => 60.,
            BuildingName::PompeEau => 120.,
            _ => unreachable!(),
        };

        match self.material_type {
            MaterialType::PUR => (self.material, factor * base_q * 4.),
            MaterialType::NORMAL => (self.material, factor * base_q * 2.),
            MaterialType::IMPUR => (self.material, factor * base_q),
        }
    }
}

#[pyclass(eq)]
#[derive(PartialEq, Debug, Clone)]
pub enum Building {
    BuildingRecipe(BuildingRecipe),
    BuildingRessourceExtractor(BuildingRessourceExtractor),
}

impl Building {
    fn get_factor(&self) -> f32 {
        match self {
            Building::BuildingRecipe(building) => {
                if building.clock_speed == 100.0 {
                    building.quantity
                } else {
                    building.clock_speed / 100 as f32 * building.quantity
                }
            }
            Building::BuildingRessourceExtractor(building) => {
                if building.clock_speed == 100.0 {
                    building.quantity
                } else {
                    building.clock_speed / 100 as f32 * building.quantity
                }
            }
        }
    }

    fn get_building_output(&self, manager: &BuildingManager) -> Result<Vec<MaterialName>> {
        match self {
            Building::BuildingRecipe(building) => {
                let recipe = building.recipe;
                let building_name = building.building;
                manager.get_output_materials(&building_name, &recipe)
            }
            Building::BuildingRessourceExtractor(building) => Ok(vec![building.material]),
        }
    }

    fn get_building_input(&self, manager: &BuildingManager) -> Result<Vec<MaterialName>> {
        match self {
            Building::BuildingRecipe(building) => {
                let recipe = building.recipe;
                let building_name = building.building;
                manager.get_input_material(&building_name, &recipe)
            }
            Building::BuildingRessourceExtractor(building) => Ok(vec![building.material]),
        }
    }
}

/// Formats the sum of two numbers as string.
#[pyfunction]
fn sum_as_string(a: usize, b: usize) -> PyResult<String> {
    Ok((a + b).to_string())
}

/// A Python module implemented in Rust.
#[pymodule]
#[pyo3(name = "scompute_rs")]
fn pyo3_example(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(sum_as_string, m)?)?;
    // m.add_function(wrap_pyfunction!(create_building_manager, m)?)?;
    m.add_class::<MaterialName>()?;
    m.add_class::<BuildingName>()?;
    m.add_class::<MaterialType>()?;
    m.add_class::<RecipeName>()?;
    m.add_class::<SCompute>()?;
    m.add_class::<Building>()?;

    Ok(())
}
