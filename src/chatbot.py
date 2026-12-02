
import os
import chromadb

from dotenv import load_dotenv
from groq import Groq
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction


# -----------------------------------------
# STEP 1: Load API key
# -----------------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")


# -----------------------------------------
# STEP 2: Initialize Groq LLM
# -----------------------------------------

llm = Groq(api_key=api_key)

MODEL_NAME = "openai/gpt-oss-20b"


# -----------------------------------------
# STEP 3: Connect to ChromaDB
# -----------------------------------------

client = chromadb.PersistentClient(path="chroma_db")

embedding_function = DefaultEmbeddingFunction()

collection = client.get_collection(
    name="shopping_faqs",
    embedding_function=embedding_function
)


# -----------------------------------------
# STEP 4: Retrieve relevant FAQs
# -----------------------------------------


def retrieve_context(question):

    # Retrieve the three closest FAQs
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    documents = results["documents"][0]
    distances = results["distances"][0]

    # Check whether any FAQ was retrieved
    if not documents:
        return ""

    # Get the distance of the closest FAQ
    best_distance = distances[0]

    # Experimental retrieval threshold
    DISTANCE_THRESHOLD = 1.1

    print("\nBest Retrieval Distance:", best_distance)

    # Reject questions with weak matches
    if best_distance > DISTANCE_THRESHOLD:
        print("No sufficiently relevant FAQ found.")
        return ""

    # Combine retrieved FAQ documents
    context = "\n\n".join(documents)

    return context



# -----------------------------------------
# STEP 5: Generate answer using LLM
# -----------------------------------------

def generate_answer(question, context):

    prompt = f"""
    You are a helpful customer support FAQ assistant
    for an online shopping platform.

    Answer the customer's question using ONLY the
    information provided in the context.

    Instructions:
    1. Do not use outside knowledge.
    2. Do not invent policies, prices, dates or information.
    3. If the context does not contain enough information
       to answer the question, say:
       "I'm sorry, I don't have enough information
       to answer that question. Please contact
       customer support."
    4. Give clear, polite and concise answers.

    Context:
    {context}

    Customer Question:
    {question}

    Answer:
    """

    response = llm.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# -----------------------------------------
# STEP 6: Complete RAG pipeline
# -----------------------------------------


def ask_question(question):

    print("\nCustomer Question:", question)

    # Retrieve relevant information
    context = retrieve_context(question)

    print("\nRetrieved Context:")
    print(context if context else "No relevant context found.")

    # Handle unsupported questions without calling the LLM
    if not context:
        answer = (
            "I'm sorry, I don't have enough information "
            "to answer that question. Please contact "
            "customer support."
        )
    else:
        answer = generate_answer(question, context)

    print("\nAssistant Answer:")
    print(answer)

    print("\n" + "=" * 60)



# -----------------------------------------
# STEP 7: Test chatbot
# -----------------------------------------

if __name__ == "__main__":

    print("Welcome to the Shopping FAQ Assistant!")

    question = input("\nEnter your question: ")

    if question.strip():
        ask_question(question)
    else:
        print("Please enter a valid question.")
