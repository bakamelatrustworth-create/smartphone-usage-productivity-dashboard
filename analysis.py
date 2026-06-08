import pandas as pd
import numpy as np

# Path to the dataset
DATA_PATH = "Data/Smartphone_Usage_Productivity_Dataset_50000.csv"


def load_data():
    """
    Load the dataset and return a pandas DataFrame.
    """
    try:
        df = pd.read_csv(DATA_PATH)
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {DATA_PATH}")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred while loading the data: {e}")
        return pd.DataFrame()


def get_summary_stats():
    """
    Return summary statistics for the dashboard.
    """
    df = load_data()

    if df.empty:
        return {}

    summary = {
        "total_users": len(df),
        "avg_phone_hours": round(df["Daily_Phone_Hours"].mean(), 2),
        "avg_social_media": round(df["Social_Media_Hours"].mean(), 2),
        "avg_productivity": round(df["Work_Productivity_Score"].mean(), 2),
    }

    return summary


def device_distribution():
    """
    Return device type distribution.
    """
    df = load_data()

    if df.empty:
        return {}

    return df["Device_Type"].value_counts().to_dict()


def gender_distribution():
    """
    Return gender distribution.
    """
    df = load_data()

    if df.empty:
        return {}

    return df["Gender"].value_counts().to_dict()


def productivity_vs_phone():
    """
    Return data for productivity vs phone usage chart.
    """
    df = load_data()

    if df.empty:
        return {
            "phone_hours": [],
            "productivity": []
        }

    data = {
        "phone_hours": df["Daily_Phone_Hours"].tolist(),
        "productivity": df["Work_Productivity_Score"].tolist()
    }

    return data