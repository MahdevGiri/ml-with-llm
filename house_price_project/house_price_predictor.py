from pathlib import Path
import joblib
import pandas as pd

# Define the path to the trained house price model
# here Path(__file__).resolve().parent gives the folder containing this script
MODEL_PATH = Path(__file__).resolve().parent / "house_price_model.joblib"

# Load the trained model once
model = joblib.load(MODEL_PATH)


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


# Test the prediction function when running this file directly
# here __name__ == "__main__" ensures this code runs only when the script is executed directly
# this code will not run if the script is imported as a module
if __name__ == "__main__":
    price = predict_house_price(
        living_area=2200,
        bedrooms=4,
        bathrooms=3,
        year_built=2000,
        zipcode=78717
    )

    print(f"Estimated house price: ${price:,.2f}")
