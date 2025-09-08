from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

# --- Enums for specific choices ---

class ToneEnum(str, Enum):
    """Enumeration for product description tones."""
    casual = "casual"
    professional = "professional"
    luxury = "luxury"

# --- Resume Checker Models ---

class ResumeCheckerRequest(BaseModel):
    """Input model for resume checking."""
    resume_text: str = Field(..., min_length=100, description="The text content of the resume.", example="Experienced software developer with expertise in Python...")
    job_description: Optional[str] = Field(None, min_length=50, description="The job description to tailor the resume against.", example="Looking for a skilled Python developer...")
    

class ResumeCheckerResponse(BaseModel):
    """Output model for resume checking results."""
    strengths: List[str]
    weaknesses: List[str]
    improvements: List[str]
    tailored_summary: str

# --- Product Description Models ---

class ProductDescriptionRequest(BaseModel):
    """Input model for product description generation."""
    product_name: str = Field(..., max_length=100, example="Smartphone X200")
    features: List[str] = Field(..., min_items=2, example=["5G connectivity", "128GB storage", "Water-resistant"])
    target_audience: str = Field(None, max_length=100, example="Tech-savvy millennials")
    tone: ToneEnum = Field(ToneEnum.professional, description="The tone of the product description.")

class ProductDescriptionResponse(BaseModel):
    """Output model for product description generation."""
    description: str

# --- Q&A Bot Models ---
class QABotRequest(BaseModel):
    """Input model for the Q&A bot."""
    knowledge_base: str = Field(..., min_length=50, description="The knowledge base text.", example="Our company specializes in...")
    question: str = Field(..., min_length=5, description="The user's question.", example="What services do you offer?")

class QABotResponse(BaseModel):
    """Output model for the Q&A bot."""
    answer: str

