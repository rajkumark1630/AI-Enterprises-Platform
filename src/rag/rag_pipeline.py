import os
import requests


from dotenv import load_dotenv
from src.rag.retriever import search_documents




# Load environment variables
load_dotenv()




def generate_rag_answer(question):


    # Step 1: Retrieve relevant documents
    results = search_documents(question, top_k=3)


    if not results:
        return {
            "question": question,
            "context": [],
            "answer": "No relevant information found."
        }


    # Step 2: Prepare context
    context = "\n\n".join(
        result["content"] for result in results
    )


    # Step 3: Create prompt
    prompt = f"""
You are an enterprise AI assistant.


Answer the question using only the provided context.


If the answer is not available in the context,
say that the information is not available.


Context:
{context}


Question:
{question}


Answer:
"""


    # Step 4: Call OpenRouter
    api_key = os.getenv("OPENROUTER_API_KEY")
    model = os.getenv(
        "OPENROUTER_MODEL",
        "openai/gpt-4o-mini"
    )


    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is missing")


    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2
        },
        timeout=60
    )


    response.raise_for_status()


    data = response.json()


    answer = data["choices"][0]["message"]["content"]


    # Step 5: Return answer and sources
    return {
        "question": question,
        "answer": answer,
        "sources": [
            result["metadata"]["file_name"]
            for result in results
        ]
    }




if __name__ == "__main__":


    question = "What is the company refund policy?"


    result = generate_rag_answer(question)


    print("\nQuestion:")
    print(result["question"])


    print("\nAI Answer:")
    print(result["answer"])


    print("\nSources:")
    for source in result["sources"]:
        print("-", source)