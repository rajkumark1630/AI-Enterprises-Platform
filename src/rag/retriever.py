from sentence_transformers import SentenceTransformer


from src.rag.vector_store import collection, embedding_model




def search_documents(query, top_k=3):


    if not query.strip():
        return []


    # Convert question into embedding
    query_embedding = embedding_model.encode(
        [query],
        convert_to_numpy=True
    ).tolist()


    # Search similar documents
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )


    search_results = []


    if results["documents"]:


        for index, document in enumerate(results["documents"][0]):


            search_results.append({
                "content": document,
                "metadata": results["metadatas"][0][index],
                "distance": results["distances"][0][index]
            })


    return search_results




if __name__ == "__main__":


    question = "What is the company refund policy?"


    results = search_documents(question)


    print("\nUser Question:", question)


    print("\nRetrieved Documents:")


    for result in results:


        print("\n----------------------------")
        print("File:", result["metadata"]["file_name"])
        print("Content:", result["content"])
        print("Distance:", result["distance"])