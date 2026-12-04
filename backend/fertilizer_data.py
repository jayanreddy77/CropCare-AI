
from backend.database import create_table, get_connection

fertilizer_data = {
    # BANANA
    "banana_bract_mosaic_virus":
        "Maintain balanced NPK nutrition with adequate potassium. Fertilizer will not cure the virus.",

    "banana_cordana":
        "Maintain balanced NPK nutrition and adequate potassium according to soil-test results. Nutrition does not cure this fungal disease.",

    "banana_healthy":
        "Use balanced NPK nutrition with adequate potassium based on soil testing and the banana growth stage.",

    "banana_insectpest":
        "Maintain balanced crop nutrition and avoid excessive nitrogen. Fertilizer does not control insect pests.",

    "banana_moko":
        "Maintain soil fertility based on soil testing. Fertilizer does not cure bacterial wilt.",

    "banana_panama":
        "Maintain balanced nutrition and good soil health. Fertilizer does not cure Fusarium wilt.",

    "banana_pestalotiopsis":
        "Maintain balanced NPK nutrition and adequate potassium based on soil testing. Fertilizer is not a disease treatment.",

    "banana_sigatoka":
        "Maintain balanced nutrition and adequate potassium. Fertilizer does not cure Sigatoka.",

    "banana_yb_sigatoka":
        "Maintain balanced nutrition according to soil testing. Fertilizer does not cure yellow Sigatoka.",

    # CAULIFLOWER
    "cauliflower_Blackrot":
        "Maintain balanced NPK nutrition based on soil testing. Fertilizer does not cure bacterial black rot.",

    "cauliflower_bacterial _spot _rot":
        "Use balanced nutrition based on soil testing. Fertilizer does not cure bacterial infection.",

    "cauliflower_downy_mildew":
        "Maintain balanced NPK nutrition and avoid excessive nitrogen. Fertilizer does not cure downy mildew.",

    "cauliflower_healthy":
        "Use balanced NPK nutrition. Correct boron or other micronutrient deficiencies only when confirmed by soil or plant testing.",

    # CHILLI
    "chilli_anthracnose":
        "Maintain balanced NPK nutrition and avoid excessive nitrogen. Fertilizer does not cure anthracnose.",

    "chilli_healthy":
        "Use balanced NPK nutrition with adequate potassium based on soil testing and crop growth stage.",

    "chilli_leafcurl":
        "Maintain balanced nutrition and avoid excessive nitrogen. Fertilizer does not control the insects or viruses associated with leaf curl.",

    "chilli_leafspot":
        "Maintain balanced NPK nutrition. Fertilizer does not cure leaf spot disease.",

    "chilli_whitefly":
        "Maintain balanced nutrition and avoid excessive nitrogen. Fertilizer does not control whiteflies.",

    "chilli_yellowish":
        "Check soil and plant nutrient status first. Correct confirmed deficiencies using crop-appropriate fertilizer.",

    # GROUNDNUT
    "groundnut_early_leaf_spot":
        "Maintain balanced nutrition based on soil testing. Fertilizer does not cure early leaf spot.",

    "groundnut_early_rust":
        "Maintain balanced crop nutrition. Fertilizer does not cure rust disease.",

    "groundnut_healthy":
        "Maintain balanced phosphorus, calcium and sulfur nutrition according to soil testing and local groundnut recommendations.",

    "groundnut_late_leaf_spot":
        "Maintain balanced nutrition based on soil testing. Fertilizer does not cure late leaf spot.",

    "groundnut_nutrition_deficiency":
        "Identify the deficient nutrient through soil or plant testing, then apply the appropriate nutrient correction recommended for groundnut.",

    "groundnut_rust":
        "Maintain balanced crop nutrition. Fertilizer does not cure rust disease.",

    # RADISH
    "radish_black_leaf_spot":
        "Maintain balanced NPK nutrition and avoid excessive nitrogen. Fertilizer does not cure leaf spot.",

    "radish_downey_mildew":
        "Maintain balanced nutrition and avoid excessive nitrogen. Fertilizer does not cure downy mildew.",

    "radish_flea_beetle":
        "Maintain balanced crop nutrition. Fertilizer does not control flea beetles.",

    "radish_healthy":
        "Use balanced NPK nutrition based on soil testing. Avoid excessive nitrogen to support healthy root development.",

    "radish_mosaic":
        "Maintain balanced nutrition and soil health. Fertilizer does not cure mosaic virus."
}


def seed_fertilizer_recommendations():
    create_table()

    conn = get_connection()
    cursor = conn.cursor()

    updated = 0

    for disease_name, recommendation in fertilizer_data.items():
        cursor.execute("""
            UPDATE diseases
            SET fertilizer_recommendation = ?
            WHERE disease_name = ?
        """, (recommendation, disease_name))

        if cursor.rowcount > 0:
            updated += 1

    conn.commit()
    conn.close()

    print("Fertilizer recommendations processed!")
    print("Classes found and updated:", updated)
    print("Classes in recommendation list:", len(fertilizer_data))
    print("Classes not found:", len(fertilizer_data) - updated)


if __name__ == "__main__":
    seed_fertilizer_recommendations()
