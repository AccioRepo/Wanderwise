import pandas as pd

def load_data():
    destinations = pd.read_csv("data/Expanded_Destinations.csv")
    reviews = pd.read_csv("data/Final_Updated_Expanded_Reviews.csv")
    history = pd.read_csv("data/Final_Updated_Expanded_UserHistory.csv")
    users = pd.read_csv("data/Final_Updated_Expanded_Users.csv")
    return destinations, reviews, history, users

def enrich_destinations(destinations, reviews):
    avg_ratings = reviews.groupby("DestinationID")["Rating"].mean().reset_index()
    enriched = destinations.merge(avg_ratings, on="DestinationID", how="left")
    enriched["Rating"].fillna(enriched["Rating"].mean(), inplace=True)
    return enriched