import pandas as pd

input_dict = {
    "area": [area],
    "bedrooms": [bedrooms],
    "location": [location_encoded]
}
input_df = pd.DataFrame(input_dict)

prediction = model.predict(input_df)
