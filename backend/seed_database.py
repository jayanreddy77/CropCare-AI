
from backend.database import create_table, add_disease

# Create database table
create_table()

# Disease information for all 30 classes
diseases = [

    # ---------------- BANANA ----------------

    (
        "banana_bract_mosaic_virus",
        "Banana",
        "Mosaic patterns on leaves and bracts",
        "Viral infection",
        "Use healthy planting material and control aphids",
        "Consult an agricultural expert for virus management"
    ),

    (
        "banana_cordana",
        "Banana",
        "Leaf spots and necrotic lesions",
        "Fungal infection",
        "Remove affected leaves and maintain field sanitation",
        "Consult an agricultural expert for suitable disease management"
    ),

    (
        "banana_healthy",
        "Banana",
        "No visible disease symptoms",
        "No disease detected",
        "Maintain proper irrigation and field sanitation",
        "No disease treatment required"
    ),

    (
        "banana_insectpest",
        "Banana",
        "Visible insect damage on leaves",
        "Insect pest infestation",
        "Monitor plants and maintain field sanitation",
        "Identify the pest before selecting a suitable control method"
    ),

    (
        "banana_moko",
        "Banana",
        "Yellowing and wilting of leaves",
        "Bacterial infection",
        "Use healthy planting material and follow field hygiene",
        "Seek agricultural expert guidance; remove infected plants according to local recommendations"
    ),

    (
        "banana_panama",
        "Banana",
        "Yellowing and wilting of leaves",
        "Fusarium fungal infection",
        "Use resistant varieties and healthy planting material",
        "Consult an agricultural expert for disease management"
    ),

    (
        "banana_pestalotiopsis",
        "Banana",
        "Leaf spots and drying of affected areas",
        "Fungal infection",
        "Remove severely affected plant material and maintain sanitation",
        "Consult an agricultural expert for suitable management"
    ),

    (
        "banana_sigatoka",
        "Banana",
        "Dark streaks and spots on leaves",
        "Fungal infection",
        "Remove affected leaves and improve field sanitation",
        "Consult an agricultural expert for suitable management"
    ),

    (
        "banana_yb_sigatoka",
        "Banana",
        "Yellowing and streak-like leaf symptoms",
        "Possible yellow Sigatoka infection",
        "Maintain field sanitation and monitor symptoms",
        "Confirm the disease before selecting management measures"
    ),

    # ---------------- CAULIFLOWER ----------------

    (
        "cauliflower_Blackrot",
        "Cauliflower",
        "Yellow V-shaped leaf lesions and dark veins",
        "Bacterial infection",
        "Use healthy seeds and maintain field sanitation",
        "Remove infected plants as locally recommended and consult an agricultural expert"
    ),

    (
        "cauliflower_bacterial _spot _rot",
        "Cauliflower",
        "Water-soaked spots and rotting tissue",
        "Possible bacterial infection",
        "Avoid unnecessary leaf wetness and maintain sanitation",
        "Confirm the disease and consult an agricultural expert"
    ),

    (
        "cauliflower_downy_mildew",
        "Cauliflower",
        "Yellow patches and downy growth on leaves",
        "Fungal-like oomycete infection",
        "Improve air circulation and avoid prolonged leaf wetness",
        "Consult an agricultural expert for suitable management"
    ),

    (
        "cauliflower_healthy",
        "Cauliflower",
        "No visible disease symptoms",
        "No disease detected",
        "Maintain proper irrigation and crop management",
        "No disease treatment required"
    ),

    # ---------------- CHILLI ----------------

    (
        "chilli_anthracnose",
        "Chilli",
        "Dark, sunken lesions on fruits",
        "Fungal infection caused by Colletotrichum species",
        "Use healthy seeds and maintain field sanitation",
        "Consult local agricultural experts for suitable fungicide recommendations"
    ),

    (
        "chilli_healthy",
        "Chilli",
        "No visible disease symptoms",
        "No disease detected",
        "Maintain proper crop management",
        "No disease treatment required"
    ),

    (
        "chilli_leafcurl",
        "Chilli",
        "Leaf curling, yellowing and reduced growth",
        "May be associated with viral infection and insect vectors",
        "Monitor insect vectors and use healthy planting material",
        "Consult an agricultural expert to identify the cause"
    ),

    (
        "chilli_leafspot",
        "Chilli",
        "Spots and lesions on leaves",
        "Possible fungal or bacterial infection",
        "Maintain field sanitation and avoid unnecessary leaf wetness",
        "Confirm the cause before choosing disease management"
    ),

    (
        "chilli_whitefly",
        "Chilli",
        "Small insects on leaf undersides and possible yellowing",
        "Whitefly infestation",
        "Monitor plants and use suitable integrated pest management",
        "Consult an agricultural expert for pest management"
    ),

    (
        "chilli_yellowish",
        "Chilli",
        "Yellowing of leaves",
        "Possible nutrient deficiency, disease or environmental stress",
        "Check soil moisture and inspect plants",
        "Identify the cause before applying corrective treatment"
    ),

    # ---------------- GROUNDNUT ----------------

    (
        "groundnut_early_leaf_spot",
        "Groundnut",
        "Small brown spots on leaves",
        "Fungal infection",
        "Maintain field sanitation and monitor crop regularly",
        "Consult an agricultural expert for suitable disease management"
    ),

    (
        "groundnut_early_rust",
        "Groundnut",
        "Rust-colored pustules on leaves",
        "Fungal rust infection",
        "Use healthy seeds and maintain crop sanitation",
        "Consult an agricultural expert for suitable management"
    ),

    (
        "groundnut_healthy",
        "Groundnut",
        "No visible disease symptoms",
        "No disease detected",
        "Maintain proper irrigation and crop management",
        "No disease treatment required"
    ),

    (
        "groundnut_late_leaf_spot",
        "Groundnut",
        "Dark leaf spots and premature leaf fall",
        "Fungal infection",
        "Maintain field sanitation and monitor crop regularly",
        "Consult an agricultural expert for suitable disease management"
    ),

    (
        "groundnut_nutrition_deficiency",
        "Groundnut",
        "Possible leaf discoloration or poor plant growth",
        "Possible nutrient deficiency",
        "Conduct soil or plant nutrient testing",
        "Correct only the confirmed nutrient deficiency using local crop recommendations"
    ),

    (
        "groundnut_rust",
        "Groundnut",
        "Rust-colored pustules on leaves",
        "Fungal rust infection",
        "Maintain field sanitation and monitor plants",
        "Consult an agricultural expert for suitable disease management"
    ),

    # ---------------- RADISH ----------------

    (
        "radish_black_leaf_spot",
        "Radish",
        "Dark spots on leaves",
        "Possible fungal infection",
        "Remove affected plant material and maintain sanitation",
        "Confirm the cause and consult an agricultural expert"
    ),

    (
        "radish_downey_mildew",
        "Radish",
        "Yellow patches and downy growth on leaves",
        "Downy mildew infection",
        "Improve air circulation and avoid prolonged leaf wetness",
        "Consult an agricultural expert for suitable management"
    ),

    (
        "radish_flea_beetle",
        "Radish",
        "Small holes and feeding damage on leaves",
        "Flea beetle infestation",
        "Monitor plants and follow integrated pest management",
        "Consult an agricultural expert for suitable pest management"
    ),

    (
        "radish_healthy",
        "Radish",
        "No visible disease symptoms",
        "No disease detected",
        "Maintain proper irrigation and crop management",
        "No disease treatment required"
    ),

    (
        "radish_mosaic",
        "Radish",
        "Mosaic patterns and leaf discoloration",
        "Possible viral infection",
        "Use healthy seeds and manage insect vectors",
        "Consult an agricultural expert for disease management"
    )
]


def seed_database():

    inserted = 0

    for disease in diseases:
        add_disease(*disease)
        inserted += 1

    print("================================")
    print("Disease database seeding complete!")
    print("Total classes processed:", inserted)
    print("================================")


if __name__ == "__main__":
    seed_database()
