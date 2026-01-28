🎌 AI Anime Suggestor
----------------------

AI Anime Suggestor is an LLM-powered anime recommendation system that provides personalized anime suggestions using semantic search and vector databases.
Built with an LLMOps mindset and deployed using Docker, Kubernetes, and GCP.


👤 Author
-----------

Abhishek Khopade

Aspiring ML Engineer | MLOps | LLMOps

🔗 GitHub: https://github.com/ABHISHEKKHOPADE

🚀 Key Highlights
------------------

Context-aware anime recommendations

LLM-powered reasoning (Groq + LangChain)

Vector search with ChromaDB

Streamlit-based interactive UI

Dockerized & Kubernetes-ready

Cloud deployment on Google Cloud Platform

🧠 How It Works
----------------------

User enters anime preferences

Text converted to embeddings (HuggingFace)

Relevant context retrieved from ChromaDB

LLM generates structured recommendations

Results shown via Streamlit UI

🏗️ Architecture Diagram
-----------------------------
User
  |
  v
Streamlit UI
  |
  v
LangChain Pipeline
  |
  |---> HuggingFace Embeddings
  |
  |---> ChromaDB (Vector Search)
  |
  v
Groq LLM
  |
  v
Anime Recommendations


🛠️ Tech Stack
--------------------

Language: Python 3.11

LLM: Groq

Framework: LangChain

Vector DB: ChromaDB

Embeddings: Sentence Transformers

UI: Streamlit

Containerization: Docker

Orchestration: Kubernetes

Cloud: Google Cloud Platform (GCP)

⚙️ Quick Start (Local)
---------------------------
git clone https://github.com/ABHISHEKKHOPADE/AI-ANIME-SUGGESTOR.git

cd AI-ANIME-SUGGESTOR

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

streamlit run app/app.py


Set env variable:

GROQ_API_KEY=your_api_key

☸️ Kubernetes (GCP)
kubectl create secret generic llmops-secrets \
--from-literal=GROQ_API_KEY=your_api_key

kubectl apply -f k8s.yaml


Access via NodePort / LoadBalancer

-----------------------------------------------------
