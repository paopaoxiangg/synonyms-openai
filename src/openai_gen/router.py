from fastapi import APIRouter, HTTPException
from src.openai_gen.schema import OpenAICreate, OpenAIResponse
from src.openai_gen.service import OpenAIService

router = APIRouter(prefix="/openai", tags=["OpenAI"])

def get_openai_service():
    """Lazy initialization of OpenAI service"""
    return OpenAIService()

@router.post("/generate-synonyms", response_model=OpenAIResponse)
async def generate_job_synonyms(request: OpenAICreate):
    """
    Generate similar job titles using OpenAI API
    
    Args:
        request: OpenAICreate model containing the job_input
        
    Returns:
        OpenAIResponse model with a list of similar job titles
    """
    try:
        openai_service = get_openai_service()
        synonyms = openai_service.generate_synonyms(request.job_input)
        return OpenAIResponse(synonyms=synonyms)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to generate synonyms: {str(e)}"
        )

@router.get("/health")
async def health_check():
    """Health check endpoint for OpenAI service"""
    return {"status": "healthy", "service": "OpenAI Synonyms Generator"}