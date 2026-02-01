# 🎌 AI Anime Suggestor

**AI Anime Suggestor** is an **LLM-powered Anime Recommendation System** that provides personalized anime suggestions using **semantic search** and **vector databases**.
The project focuses on **LLMOps concepts, prompt pipelines, embeddings, and containerized deployment**.

---
<img width="1913" height="869" alt="image" src="https://github.com/user-attachments/assets/cb1eb2b0-0fbf-41ee-b25c-ea9e00eb7334" />


## 👤 Author

**Abhishek Khopade**

Aspiring **ML Engineer | MLOps | LLMOps**

🔗 GitHub:
[https://github.com/ABHISHEKKHOPADE](https://github.com/ABHISHEKKHOPADE)

---

## 🚀 Key Highlights

* Context-aware anime recommendations
* LLM-powered reasoning using **Groq + LangChain**
* Vector similarity search with **ChromaDB**
* Interactive **Streamlit UI**
* Semantic search using embeddings
* Modular and scalable architecture
* **Dockerized deployment**

---

## 🧠 How It Works

1. User enters anime preferences or keywords
2. Input text is converted into **embeddings** using HuggingFace models
3. Relevant anime context is retrieved from **ChromaDB Vector Database**
4. **Groq LLM** processes retrieved context and generates structured recommendations
5. Results are displayed through the **Streamlit UI**

---

## 🏗️ Architecture Flow

```
User
  ↓
Streamlit UI
  ↓
LangChain Pipeline
  ├── HuggingFace Embeddings
  ├── ChromaDB Vector Search
  ↓
Groq LLM
  ↓
Anime Recommendations
```

---

## 🛠️ Tech Stack

### Core

* **Python 3.11**
* **LangChain**
* **Groq LLM**

### AI / Data

* **HuggingFace Sentence Transformers**
* **ChromaDB (Vector Database)**

### Frontend

* **Streamlit**

### DevOps / Tools

* **Docker**
* **Git & GitHub**

---

## ⚙️ Quick Start (Local Setup)

### 1. Clone Repository

```bash
git clone https://github.com/ABHISHEKKHOPADE/AI-ANIME-SUGGESTOR.git
cd AI-ANIME-SUGGESTOR
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

**Activate Environment**

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Environment Variable

```bash
GROQ_API_KEY=your_api_key
HUGGUNGFACE_API_KEY=your_api_key
```

### 5. Run Application

```bash
streamlit run app/app.py
```

---

## 🐳 Docker Setup

### Build Image

```bash
docker build -t ai-anime-suggestor .
```

### Run Container

```bash
docker run -p 8501:8501 ai-anime-suggestor
```

---

## 🔍 Core Concepts Demonstrated

* Semantic Search
* Vector Databases
* Embeddings & Similarity Matching
* Prompt Engineering
* LLM Orchestration with LangChain
* LLMOps Project Structure
* Containerization with Docker

---

## 🧪 Future Improvements

* User authentication & profiles
* Hybrid recommendation system
* Feedback-based personalization
* Automated testing pipeline
* CI/CD integration

---

## 📚 Key Learnings

* Building LLM pipelines end-to-end
* Working with vector databases
* Embedding generation & retrieval
* Prompt structuring for recommendations
* UI + LLM integration
* Docker deployment workflow

---

## 🤝 Contribution

Pull requests are welcome.
For major changes, open an issue first to discuss improvements.

---
