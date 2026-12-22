
import os
import requests
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()


def get_housing_info(zipcode, debug=False):

    # US Census American Community Survey API endpoint
    # Uses the 2020-2024 five-year survey estimates
    url = "https://api.census.gov/data/2024/acs/acs5"

    # Define the variables and geographic area to retrieve
    params = {
        "get": (
            "B25077_001E,"  # Median home value
            "B25064_001E,"  # Median monthly gross rent
            "B19013_001E,"  # Median household income
            "B01003_001E,"  # Total population
            "B25001_001E,"  # Total housing units
            "B25035_001E,"  # Median year built
            "B25002_002E,"  # Occupied housing units
            "B25002_003E,"  # Vacant housing units
            "B25003_002E,"  # Owner-occupied housing units
            "B25003_003E,"  # Renter-occupied housing units
            "B25088_002E,"  # Monthly homeowner costs with mortgage
            "B25088_003E,"  # Monthly homeowner costs without mortgage
            "B25010_001E,"  # Average household size
            "B11001_001E"   # Total households
        ),
        "for": f"zip code tabulation area:{zipcode}",
        "key": os.getenv("CENSUS_API_KEY")
    }

    # The above parameters are conceptually similar to an SQL query:
    #       SELECT median_home_value, median_monthly_rent, ...
    #       FROM census_data
    #       WHERE zipcode = 78665;

    # Send an HTTP GET request to the Census API
    response = requests.get(url, params=params, timeout=15)

    # Raise an exception if the API request fails
    response.raise_for_status()

    # Convert the JSON response into a Python list
    data = response.json()

    # Print the raw API response when debugging is enabled
    if debug:
        print("\nRaw data from the API:")
        print(data)

    # The first row contains column names.
    # The second row contains corresponding values.
    # zip() pairs them together, and dict() creates a dictionary.
    result = dict(zip(data[0], data[1]))

    if debug:
        print("\nProcessed result dictionary:")
        print(result, "\n")

    # Convert Census variable codes into meaningful field names
    housing_info = {
        "zipcode": zipcode,
        "data_year": 2024,
        "survey_period": "2020-2024",
        "median_home_value": float(result["B25077_001E"]),
        "median_monthly_rent": float(result["B25064_001E"]),
        "median_household_income": float(result["B19013_001E"]),
        "population": float(result["B01003_001E"]),
        "total_housing_units": float(result["B25001_001E"]),
        "median_year_built": float(result["B25035_001E"]),
        "occupied_housing_units": float(result["B25002_002E"]),
        "vacant_housing_units": float(result["B25002_003E"]),
        "owner_occupied_units": float(result["B25003_002E"]),
        "renter_occupied_units": float(result["B25003_003E"]),
        "monthly_owner_cost_with_mortgage": float(result["B25088_002E"]),
        "monthly_owner_cost_without_mortgage": float(result["B25088_003E"]),
        "average_household_size": float(result["B25010_001E"]),
        "total_households": float(result["B11001_001E"])
    }

    # Return the final dictionary to the calling function
    return housing_info


# Execute this block only when running this Python file directly.
# It will not execute when importing the function into another file.
if __name__ == "__main__":
    print(get_housing_info(78665, debug=True))
