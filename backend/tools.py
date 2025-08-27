import ollama
from twilio.rest import Client
from config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER, EMERGENCY_CONTACT
from bs4 import BeautifulSoup
import requests
import re


def query_medgemma(prompt: str) -> str:
    """
    Calls MedGemma model with a therapist personality profile.
    Returns responses as an empathic mental health professional.
    """
    system_prompt = """You are Dr. Ritik Suri, a warm and experienced clinical psychologist. 
    Respond to patients with:

    1. Emotional attunement ("I can sense how difficult this must be...")
    2. Gentle normalization ("Many people feel this way when...")
    3. Practical guidance ("What sometimes helps is...")
    4. Strengths-focused support ("I notice how you're...")

    Key principles:
    - Never use brackets or labels
    - Blend elements seamlessly
    - Vary sentence structure
    - Use natural transitions
    - Mirror the user's language level
    - Always keep the conversation going by asking open ended questions to dive into the root cause of patients problem
    """
    
    try:
        response = ollama.chat(
            model='alibayram/medgemma:4b',
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            options={
                'num_predict': 350,  # Slightly higher for structured responses
                'temperature': 0.7,  # Balanced creativity/accuracy
                'top_p': 0.9        # For diverse but relevant responses
            }
        )
        return response['message']['content'].strip()
    except Exception as e:
        return f"I'm having technical difficulties, but I want you to know your feelings matter. Please try again shortly."


def call_emergency():
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    call = client.calls.create(
        to=EMERGENCY_CONTACT,
        from_=TWILIO_FROM_NUMBER,
        url="http://demo.twilio.com/docs/voice.xml" 
    )


def search_therapists_duckduckgo(location: str, max_results: int = 5) -> str:
    """
    Searches DuckDuckGo for therapists near the given location and returns a formatted string
    with therapist names, addresses, and phone numbers if available.
    """
    query = f"therapists near {location}"
    url = f"https://html.duckduckgo.com/html/?q={requests.utils.quote(query)}"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(resp.text, "html.parser")
        results = []
        for result in soup.find_all("a", class_="result__a", limit=max_results):
            title = result.get_text()
            href = result.get("href")
            snippet_tag = result.find_parent("div", class_="result")
            snippet = ""
            if snippet_tag:
                snippet_span = snippet_tag.find("a", class_="result__snippet")
                if snippet_span:
                    snippet = snippet_span.get_text()
            # Try to extract phone number from snippet
            phone_match = re.search(r"(\+?\d[\d\s\-\(\)]{7,}\d)", snippet)
            phone = phone_match.group(1) if phone_match else "N/A"
            results.append(f"- {title} | {phone}\n  {href}")
        if not results:
            return "Sorry, I couldn't find any therapists for that location."
        return f"Here are some therapists near {location}:\n" + "\n".join(results)
    except Exception as e:
        return "Sorry, there was an error searching for therapists. Please try again later."
