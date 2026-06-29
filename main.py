from app.rag.loader import load_pdf
from app.rag.section_chunker import create_sections
from app.rag.embeddings import create_embeddings, model
from app.rag.retriever import retrieve


def main():

    text = load_pdf("data/resume.pdf")

    sections = create_sections(text)

    documents = list(sections.values())

    embeddings = create_embeddings(documents)

    query = "Tell me about Pawan's work experience"

    results = retrieve(
        query,
        sections,
        embeddings,
        model
    )

    for result in results:

        print("\nSECTION:", result["section"])
        print("SCORE:", round(result["score"], 4))

        print("\nCONTENT:")
        print(result["content"][:300])

        print("\n" + "-" * 50)


if __name__ == "__main__":
    main()