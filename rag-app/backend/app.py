from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx

app = FastAPI()

# ✅ Add this to enable cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 👈 Replace with ["http://frontend.madonna"] in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Placeholder for vector store
documents = [
    {"content": "Madonna is a pop icon known for her impact on music and fashion."},
    {"content": "Mistral is a lightweight open-source LLM designed for performance."},
]

class Query(BaseModel):
    question: str

@app.post("/query")
async def query_rag(q: Query):
    # Simulate vector search
    relevant = [doc["content"] for doc in documents if q.question.lower() in doc["content"].lower()]
    context = "\n".join(relevant) if relevant else "No relevant documents found."

    # Call Ollama (Mistral) locally
    async with httpx.AsyncClient() as client:
        try:
            res = await client.post(
                "http://host.docker.internal:11434/api/generate",
                json={
                    "model": "mistral",
                    "prompt": f"Answer based on context:\n{context}\n\nQuestion: {q.question}",
                    "stream": False
                }
            )
            data = res.json()
            return {"answer": data.get("response", "No response")}
        except Exception as e:
            return {"answer": f"LLM call failed: {str(e)}"}
