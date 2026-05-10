from search.engine import build_index

def test_search():
    # Load search engine
    search_engine = build_index("data/train.csv")

    query = "a"
    top_k = 5

    results = search_engine.search(query, top_k=top_k)

    # Basic assertions
    assert not results.empty, "Results should not be empty"
    assert len(results) <= top_k, "Results length should not exceed top_k"

    # Ensure each result contains the query (case-insensitive)
    for _, row in results.iterrows():
        assert query.lower() in row["text"].lower()
        print(f"Score: {row['score']:.4f} | Text: {row['text']}")
