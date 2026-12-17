import pandas as pd

SEASON_LABELS = {1: "winter", 2: "spring", 3: "summer", 4: "fall"}
WEATHER_LABELS = {1: "clear", 2: "mist", 3: "light rain/snow", 4: "heavy rain/snow"}


def load_bikes(path: str) -> pd.DataFrame:
    """Load a bike-sharing CSV with dteday parsed and season/weathersit as labelled categories."""
    df = pd.read_csv(path, parse_dates=["dteday"])
    df["season"] = df["season"].map(SEASON_LABELS).astype("category")
    df["weathersit"] = df["weathersit"].map(WEATHER_LABELS).astype("category")
    return df
