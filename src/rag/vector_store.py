import chromadb
from sentence_transformers import SentenceTransformer


from src.rag.chunking import create_chunks




# Embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ChromaDB persistent storage
client = chromadb.PersistentClient(
    path="artifacts/chroma_db"
)


# Create or connect collection
collection = client.get_or_create_collection(
    name="enterprise_knowledge",
    metadata={"hnsw:space": "cosine"}
)




def store_documents():


    chunks = create_chunks()


    if not chunks:
        print("No documents found.")
        return


    ids = []
    texts = []
    metadatas = []


    for index, chunk in enumerate(chunks):


        ids.append(
            f"{chunk['file_name']}_{chunk['chunk_id']}"
        )


        texts.append(chunk["content"])


        metadatas.append({
            "file_name": chunk["file_name"],
            "chunk_id": chunk["chunk_id"]
        })


    # Generate embeddings
    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True
    ).tolist()


    # Store in ChromaDB
    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )


    print("\nDocuments stored successfully!")
    print("Total chunks stored:", len(ids))




if __name__ == "__main__":


    store_documents()


    print(
        "Total records in database:",
        collection.count()
    )