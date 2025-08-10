from typing import Union
from fastapi import FastAPI
from src.openai_gen.router import router as openai_router

app = FastAPI(
    title="Synonyms OpenAI API",
    description="API for generating job synonyms using OpenAI and Elasticsearch",
    version="1.0.0"
)

# Include routers
app.include_router(openai_router)
# TODO: Add elasticsearch router when implemented
# app.include_router(elasticsearch_router)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Synonyms OpenAI API", 
        "version": "1.0.0",
        "endpoints": {
            "openai": "/openai/generate-synonyms",
            "elasticsearch": "Coming soon...",
            "docs": "/docs"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Synonyms OpenAI API"}