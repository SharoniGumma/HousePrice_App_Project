from config import collection
import pandas as pd

def load_data():
    data = list(collection.find({}, {"_id": 0}))  # exclude MongoDB _id
    df = pd.DataFrame(data)
    
    # Encode location manually
    df["location"] = df["location"].map({"Urban": 1, "Suburban": 0})
    return df
