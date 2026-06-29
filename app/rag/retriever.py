from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def retrieve(query, sections, embeddings, model):

    query_embedding = model.encode([query])

    similarities = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    section_names = list(sections.keys())
    section_contents = list(sections.values())

    top_indices = np.argsort(similarities)[-3:][::-1]

    results = []

    for idx in top_indices:

        results.append({
            "section": section_names[idx],
            "score": similarities[idx],
            "content": section_contents[idx]
        })

    return results