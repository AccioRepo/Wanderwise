from sklearn.feature_extraction.text import TfidfVectorizer
from rank_bm25 import BM25Okapi

def build_indices(destinations):
    # Build corpus from available text fields
    corpus = (
        destinations["Name"].fillna("") + " " +
        destinations["Type"].fillna("") + " " +
        destinations["State"].fillna("") + " " +
        destinations["BestTimeToVisit"].fillna("")
    ).tolist()

    tfidf = TfidfVectorizer()
    tfidf_matrix = tfidf.fit_transform(corpus)
    bm25 = BM25Okapi([text.lower().split() for text in corpus])
    return tfidf, tfidf_matrix, bm25, corpus


def rank_destinations(query, destinations, tfidf, tfidf_matrix, bm25, method="bm25", top_k=5):
    if method == "bm25":
        scores = bm25.get_scores(query.lower().split())
    else:
        query_vec = tfidf.transform([query])
        scores = (tfidf_matrix * query_vec.T).toarray().flatten()

    destinations = destinations.copy()
    destinations["Score"] = scores
    top = destinations.sort_values("Score", ascending=False).head(top_k)

    results = []
    for _, row in top.iterrows():
        results.append({
            "Name": row["Name"],
            "Type": row["Type"],
            "Rating": row["Rating"],
            "State": row["State"],
            "Score": row["Score"],
            "Reason": f"Matched your preference '{query}' with {row['Type']} (score: {row['Score']:.2f})"
        })
    return results