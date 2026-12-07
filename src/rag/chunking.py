from src.rag.document_loader import load_documents

def split_text(text, chunk_size=500, overlap=100):
    """
    Split text into smaller chunks with overlap.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks

def create_chunks():
    documents = load_documents()

    all_chunks = []

    for document in documents:

        text_chunks = split_text(document["content"])

        for index, chunk in enumerate(text_chunks):

            all_chunks.append({
                "file_name": document["file_name"],
                "chunk_id": index,
                "content": chunk
            })

    return all_chunks

if __name__ == "__main__":

    chunks = create_chunks()

    print("\nTotal Documents Processed:", 3)
    print("Total Chunks Created:", len(chunks))

    for chunk in chunks:
        print("\n----------------------------")
        print("File:", chunk["file_name"])
        print("Chunk ID:", chunk["chunk_id"])
        print("Content:", chunk["content"])