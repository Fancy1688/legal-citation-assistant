from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import re
from citation_parser import CitationParser
from citation_validator import CitationValidator
from suggestion_engine import SuggestionEngine

app = FastAPI(
    title="Legal Citation Assistant",
    description="An app to parse, validate, and suggest legal citations in South African legal documents",
    version="1.0.0"
)

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
parser = CitationParser()
validator = CitationValidator()
suggestion_engine = SuggestionEngine()

# Data models
class TextInput(BaseModel):
    text: str

class Citation(BaseModel):
    text: str
    type: str  # "act", "case", "regulation"
    start_pos: int
    end_pos: int
    valid: bool
    suggestion: Optional[str]

class AnalysisResponse(BaseModel):
    original_text: str
    citations_found: List[Citation]
    total_citations: int
    valid_citations: int
    message: str

@app.get("/")
def read_root():
    return {
        "message": "Legal Citation Assistant API",
        "version": "1.0.0",
        "endpoints": {
            "analyze_text": "/api/analyze",
            "upload_document": "/api/upload",
            "validate_citation": "/api/validate"
        }
    }

@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_text(input_data: TextInput):
    """
    Analyze text for legal citations, validate them, and provide suggestions
    """
    text = input_data.text
    
    if not text or len(text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    # Parse citations from text
    citations = parser.parse_citations(text)
    
    # Validate and get suggestions
    enriched_citations = []
    valid_count = 0
    
    for citation in citations:
        is_valid = validator.validate_citation(citation)
        suggestion = suggestion_engine.suggest_correct_format(citation) if not is_valid else None
        
        enriched_citations.append(Citation(
            text=citation['text'],
            type=citation['type'],
            start_pos=citation['start'],
            end_pos=citation['end'],
            valid=is_valid,
            suggestion=suggestion
        ))
        
        if is_valid:
            valid_count += 1
    
    return AnalysisResponse(
        original_text=text,
        citations_found=enriched_citations,
        total_citations=len(enriched_citations),
        valid_citations=valid_count,
        message=f"Found {len(enriched_citations)} citations. {valid_count} are valid."
    )

@app.post("/api/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document and analyze it for citations
    """
    if not file.filename.endswith(('.txt', '.pdf')):
        raise HTTPException(status_code=400, detail="Only .txt and .pdf files are supported")
    
    contents = await file.read()
    text = contents.decode("utf-8")
    
    citations = parser.parse_citations(text)
    
    return {
        "filename": file.filename,
        "citations_found": len(citations),
        "citations": citations
    }

@app.post("/api/validate")
async def validate_single_citation(citation_text: str):
    """
    Validate a single citation
    """
    is_valid = validator.validate_citation({'text': citation_text, 'type': 'unknown'})
    suggestion = suggestion_engine.suggest_correct_format({'text': citation_text})
    
    return {
        "citation": citation_text,
        "valid": is_valid,
        "suggestion": suggestion
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)