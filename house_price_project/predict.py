from pathlib import Path

import joblib
import pandas as pd

# Load the trained house price model
model = joblib.load(Path(__file__).with_name("house_price_model.joblib"))


def predict_house_price(living_area, bedrooms, bathrooms, year_built, zipcode):

    # Prepare input data using the original feature names
    house = pd.DataFrame([{
        "livingAreaSqFt": living_area,
        "numOfBedrooms": bedrooms,
        "numOfBathrooms": bathrooms,
        "yearBuilt": year_built,
        "zipcode": zipcode
    }])

    # Predict the house price
    prediction = model.predict(house)

    return round(float(prediction[0]), 2)


# Example usage of the predict_house_price function
if __name__ == "__main__":
    price = predict_house_price(
        living_area=2200,
        bedrooms=4,
        bathrooms=3,
        year_built=2000,
        zipcode=78717
    )

    print(f"Estimated house price: ${price:,.2f}")
