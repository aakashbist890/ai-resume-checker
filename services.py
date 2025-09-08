import os
from openai import OpenAI
from dotenv import load_dotenv
import json
from typing import Optional

# Load environment variables from a .env file
load_dotenv()

# ---OpenAI API Client Initialization---
# It's best practice to handle the API key securely
# Ensure you have your OpenAI API key set in the environment variable 'OPENAI_API_KEY'
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("OPENAI_API_KEY is not set in the environment variables.")

client = OpenAI(api_key=api_key)

# ---Service Function for AI Tools ---

def analyze_resume(resume_text: str, job_description: Optional[str]) -> dict:
    """
    Uses OpenAI to analyze a resume against a job description.

    Args:
        resume_text (str): The text content of the resume.
        job_description (Optional[str]): The job description to tailor the resume against.
    
    Returns:
        A dictionary containing strengths, weaknesses, improvements, and a tailored summary.
    """
    system_prompt = """
    You are an expert career coach and resume reviewer. Your task is to analyze a resume,
    and optionally a job description, to provide constructive feedback.
    Output your response in a valid JSON format with the keys: "strengths", "weaknesses", "improvements", and "tailored_summary".
    - "strengths": A list of strings highlighting what the resume does well.
    - "weaknesses": A list of strings pointing out areas for improvement.
    - "improvements": A list of actionable suggestions to make the resume stronger.
    - "tailored_summary": A 2-3 sentence professional summary, tailored to the job description if provided.
    """
    user_prompt = f"Resume Text:\n{resume_text}\n"
    if job_description:
        user_prompt += f"Job Description:\n{job_description}\n"
    else:
        user_prompt += "No job description provided. Analyze the resume for general quality.\n"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.5,
        )
        content = response.choices[0].message.content
        return json.loads(content)
    except Exception as e:
        print(f"Error in analyze_resume: {e}")
        return {"strengths": [], "weaknesses": [], "improvements": ["Error processing the request. Please try again later"], "tailored_summary": "Could not generate summary due to an error."}


def generate_product_description(product_name: str, features: list, target_audience: str, tone: str) -> str:
    """
    Generates a product description using OpenAI.

    Args:
        product_name: The name of the product.
        features: A list of key features.
        target_audience: The intended customer.
        tone: The desired tone (e.g., casual, professional).

    Returns:
        A string containing the generated product description.
    """
    system_prompt = f"""
    You are an expert copywriter specializing in persuasive, SEO-friendly product descriptions.
    Your goal is to create a compelling description based on the provided details.
    The tone should be {tone}. Include relevant keywords naturally.
    """

    features_str = "\n- ".join(features)
    user_prompt = f"""
    Generate a product description for the following product:

    Product Name: {product_name}
    Key Features:
    - {features_str}
    Target Audience: {target_audience}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=250
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error calling OpenAI: {e}")
        return "Error: Could not generate product description."


def answer_from_knowledge_base(knowledge_base: str, question: str) -> str:
    """
    Answers a question based only on the provided knowledge base.

    Args:
        knowledge_base: The context text.
        question: The user's question.

    Returns:
        A string with the answer.
    """
    system_prompt = """
    You are a Q&A bot. Your task is to answer the user's question based *only* on the
    provided knowledge base. If the answer is not found in the knowledge base, you must
    state that you cannot answer based on the information provided.
    Do not use any external knowledge.
    """
    user_prompt = f"""
    Knowledge Base:
    ---
    {knowledge_base}
    ---
    Question: {question}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2, # Lower temperature for more factual, less creative answers
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error calling OpenAI: {e}")
        return "Error: Could not process the question."