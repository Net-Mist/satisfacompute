use std::{
    cmp::Reverse,
    collections::{BinaryHeap, HashMap},
};

use crate::{models::material_name::MaterialName, Building, SCompute};

#[derive(Debug, Clone)]
pub struct BuildingStatus {
    pub processed: bool,
    pub available_ressources: HashMap<MaterialName, f32>,
    pub defined_factor: f32,
    pub real_factor: f32,

    // these 2 fields are set after the real_factor has been computed
    // and recipe executed.
    pub consumed_ressources: HashMap<MaterialName, f32>,
    pub created_ressources: HashMap<MaterialName, f32>,
}

impl BuildingStatus {
    // consume the ressource and return the quantity of ressources that
    // still need to be consumed
    pub fn consume(&mut self, material: MaterialName, quantity: f32) -> f32 {
        if !self.available_ressources.contains_key(&material) {
            return quantity;
        }
        let available = self.available_ressources.entry(material).or_default();

        let quantity_really_consumed = quantity.min(*available);
        *available -= quantity_really_consumed;
        quantity - quantity_really_consumed
    }
}

pub fn create_all_building_status(buildings: &Vec<Building>) -> Vec<BuildingStatus> {
    buildings
        .iter()
        .map(|building| BuildingStatus {
            // building,
            processed: false,
            available_ressources: HashMap::new(),
            defined_factor: building.get_factor(),
            real_factor: 0.0,
            consumed_ressources: HashMap::new(),
            created_ressources: HashMap::new(),
        })
        .collect()
}

pub fn process_sources_buildings(
    s_compute: &SCompute,
    status: &mut Vec<BuildingStatus>,
) -> BinaryHeap<Reverse<usize>> {
    let mut next_to_process = BinaryHeap::new();
    s_compute
        .buildings
        .iter()
        .enumerate()
        .filter_map(|(i, building)| {
            return match building {
                Building::BuildingRecipe(_) => None,
                Building::BuildingRessourceExtractor(b) => Some((i, b)),
            };
        })
        .for_each(|(i, building)| {
            status[i].processed = true;
            // then we just need to compute the generated ressources
            let r = building.get_output_ressources();
            status[i].available_ressources.insert(r.0, r.1);
            status[i].real_factor = status[i].defined_factor;
            status[i].created_ressources.insert(r.0, r.1);

            // find connected building and add the to next_to_process
            for b in s_compute.get_next_building(i) {
                next_to_process.push(Reverse(b))
            }
        });
    next_to_process
}
