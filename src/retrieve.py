
import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

client = chromadb.PersistentClient(path="chroma_db")

embedding_function = DefaultEmbeddingFunction()

collection = client.get_collection(
    name="shopping_faqs",
    embedding_function=embedding_function
)

test_questions = [
    "How long does delivery take?",
    "How can I get my money back?",
    "What payment methods are accepted?",
    "Can I cancel my order?",
    "Do you provide international shipping?",
    "What is the capital of France?"
]

for question in test_questions:

    results = collection.query(
        query_texts=[question],
        n_results=1
    )

    print("\nQuestion:", question)
    print("Retrieved FAQ:", results["documents"][0][0])
    print("Distance:", results["distances"][0][0])
    print("-" * 60)
