from pathlib import Path

# Project root folder
BASE_DIR = Path(__file__).resolve().parents[2]

# RAG documents folder
DOCUMENTS_DIR = BASE_DIR / "documents" / "rag_docs"

def load_documents():
    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.txt"):

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            if content.strip():
                documents.append({
                    "file_name": file_path.name,
                    "content": content
                })


                print(f"Loaded: {file_path.name}")


        except Exception as error:
            print(f"Error loading {file_path.name}: {error}")

    return documents


if __name__ == "__main__":

    loaded_documents = load_documents()

    print("\nTotal Documents:", len(loaded_documents))

    for document in loaded_documents:
        print("\nFile:", document["file_name"])
        print("Content Preview:")
        print(document["content"][:200])