# /ai_tools_app/main.py

from fastapi import FastAPI, HTTPException, Body
from typing import Optional

# Import models and services from other files
import models
import services

# --- FastAPI App Initialization ---
app = FastAPI(
    title="AI-Powered Developer Tools API",
    description="A collection of AI tools for resume checking, product descriptions, and Q&A.",
    version="1.0.0",
)

# --- API Endpoints ---

@app.post("/tools/resume-checker", response_model=models.ResumeCheckerResponse, tags=["AI Tools"])
async def resume_checker(request: models.ResumeCheckerRequest = Body(...)):
    """
    Analyzes a resume against an optional job description.

    This endpoint provides feedback on a resume's strengths, weaknesses, and potential
    improvements, and generates a tailored summary.
    """
    try:
        result = services.analyze_resume(request.resume_text, request.job_description)
        # The service returns a dict, so we instantiate the Pydantic model for response validation
        return models.ResumeCheckerResponse(**result)
    except Exception as e:
        # Catch potential exceptions from the service layer
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tools/product-description", response_model=models.ProductDescriptionResponse, tags=["AI Tools"])
async def product_description_generator(request: models.ProductDescriptionRequest = Body(...)):
    """
    Generates a persuasive, SEO-friendly product description.

    Provide product details and a desired tone to create compelling marketing copy.
    """
    try:
        description = services.generate_product_description(
            product_name=request.product_name,
            features=request.features,
            target_audience=request.target_audience,
            tone=request.tone.value # Pass the enum's string value
        )
        return models.ProductDescriptionResponse(description=description)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/tools/qa-bot", response_model=models.QABotResponse, tags=["AI Tools"])
async def qa_bot(request: models.QABotRequest = Body(...)):
    """
    Answers a question based on a provided knowledge base.

    This bot will only use the text you provide in the `knowledge_base` field
    to answer the `question`.
    """
    try:
        answer = services.answer_from_knowledge_base(
            knowledge_base=request.knowledge_base,
            question=request.question
        )
        return models.QABotResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# --- Health Check Endpoint ---
@app.get("/", tags=["Health"])
async def read_root():
    """A simple health check endpoint."""
    return {"status": "ok", "message": "Welcome to the AI Tools API!"}

# --- To run the app, use the following command in your terminal: ---
# uvicorn main:app --reload