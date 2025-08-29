# seed_plants.py

from app import app, db
from models import Plant
from plants_data import plants  # assuming you moved the data here

with app.app_context():
    for plant in plants:
        # Check if the plant already exists
        existing = Plant.query.filter_by(name=plant["name"]).first()
        if not existing:
            # Handle 'type' safely
            plant_type = plant.get("type", "غير مصنف")

            new_plant = Plant(
                # id=plant["id"],
                name=plant["name"],
                image=plant["image"],
                type=plant_type,
                description=plant["description"],
                is_approved=True
            )
            db.session.add(new_plant)

    db.session.commit()
    print("✅ All plants added successfully!")
