from fastapi import FastAPI, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests
import json
from typing import Optional

app = FastAPI(
    title="LLaMA Text Summarizer API",
    description="A FastAPI backend for text summarization using LLaMA via Ollama",
    version="1.0.0"
)

# Add CORS middleware to allow requests from Streamlit
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama2"

@app.get("/")
def read_root():
    return {"message": "LLaMA Text Summarizer API is running!"}

@app.get("/health")
def health_check():
    """Check if Ollama is running and accessible"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            return {"status": "healthy", "ollama": "connected"}
        else:
            return {"status": "unhealthy", "ollama": "disconnected"}
    except requests.exceptions.RequestException:
        return {"status": "unhealthy", "ollama": "disconnected"}

@app.post("/summarize/")
def summarize_text(
    text: str = Form(...),
    model: Optional[str] = Form(DEFAULT_MODEL),
    max_length: Optional[int] = Form(150)
):
    """
    Summarize the provided text using LLaMA model via Ollama
    """
    if not text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    if len(text) < 50:
        raise HTTPException(status_code=400, detail="Text is too short to summarize (minimum 50 characters)")
    
    try:
        # Create a more detailed prompt for better summarization
        prompt = f"""Please provide a concise summary of the following text in approximately {max_length} words. Focus on the main points and key information:

Text to summarize:
{text}

Summary:"""

        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.3,
                "top_p": 0.9,
                "max_tokens": max_length * 2
            }
        }
        
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=60  # Increase timeout for longer texts
        )
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=500, 
                detail=f"Ollama API error: {response.status_code}"
            )
        
        result = response.json()
        summary = result.get("response", "").strip()
        
        if not summary:
            raise HTTPException(
                status_code=500,
                detail="Failed to generate summary"
            )
        
        return {
            "summary": summary,
            "original_length": len(text),
            "summary_length": len(summary),
            "model_used": model
        }
        
    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="Request timeout - the text might be too long"
        )
    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama. Make sure Ollama is running on localhost:11434"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(e)}"
        )

@app.get("/models/")
def list_available_models():
    """Get list of available models from Ollama"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=10)
        if response.status_code == 200:
            models = response.json()
            return {"models": [model["name"] for model in models.get("models", [])]}
        else:
            return {"models": [DEFAULT_MODEL]}
    except:
        return {"models": [DEFAULT_MODEL]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
