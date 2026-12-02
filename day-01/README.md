# Online Shopping FAQ Assistant using RAG

## Project Overview

This project implements an AI-powered FAQ assistant for an online shopping platform using Retrieval-Augmented Generation (RAG).

The assistant retrieves relevant information from a predefined FAQ dataset and uses a Large Language Model (LLM) to generate clear and helpful answers.

## Project Objectives

- Build a basic RAG application.
- Store FAQ information in a vector database.
- Retrieve relevant FAQs based on customer questions.
- Generate answers using an LLM.
- Handle unsupported questions without making up information.

## Technologies Used

- **Python** – Application development
- **ChromaDB** – Vector database
- **Default Embedding Function** – Converts FAQ text into numerical vectors
- **Groq API** – LLM integration
- **GPT-OSS-20B** – Language model
- **Jupyter Notebook** – Implementation and demonstration
- **python-dotenv** – Secure API key management

## Project Structure

```text
ai-training/
├── day-01/
│   ├── assignment.ipynb
│   ├── data/
│   │   └── faqs.json
│   ├── src/
│   │   ├── chatbot.py
│   │   ├── create_database.py
│   │   ├── retrieve.py
│   │   └── test_groq.py
│   ├── requirements.txt
│   └── README.md
├── .gitignore
└── .venv/              # Local environment; not uploaded to GitHub
```

## How the Application Works

1. Customer enters a question.
2. The question is converted into an embedding.
3. ChromaDB searches for the three closest FAQ matches.
4. The retrieval threshold checks whether the closest result is sufficiently relevant.
5. Retrieved FAQ information is passed to the Groq LLM.
6. The LLM generates an answer using the provided context.
7. If relevant information is unavailable, the assistant returns a fallback response.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FAQ_RAG_Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

### 5. Initialize the vector database

```bash
python src/create_database.py
```

### 6. Run the chatbot

```bash
python src/chatbot.py
```

Alternatively, open and execute:

```text
notebooks/AI_Assignment.ipynb
```

## Sample Questions

- How long does delivery take?
- How can I get my money back?
- What payment methods are accepted?
- Can I cancel my order?
- Do you provide international shipping?

## Handling Unsupported Questions

If a customer asks something outside the available FAQ information, the assistant responds:

"I'm sorry, I don't have enough information to answer that question. Please contact customer support."

## Testing

The application was tested with six questions covering:

- Delivery information
- Refund process
- Payment methods
- Order cancellation
- Unsupported international shipping information
- Unrelated general knowledge questions

The assistant successfully answered supported questions and returned fallback responses for unsupported questions.

## Conclusion

This project demonstrates how Retrieval-Augmented Generation can be used to build a simple customer-support assistant.

By combining semantic search with an LLM, the application provides relevant, context-based answers while reducing the risk of generating unsupported information.
