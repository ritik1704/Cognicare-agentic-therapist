# CogniCare 🧠

A modern, agentic AI-powered mental health therapist app built with Streamlit, LangGraph, and advanced AI tools. CogniCare provides supportive, confidential conversations, helps you find local therapists, and can even initiate emergency calls in adverse situations.

## Features

- **Chat with an AI Mental Health Therapist**  
  Get empathetic, specialized guidance powered by the MedGamma Ollama model.
- **Find Therapists Near You**  
  Uses DuckDuckGo to search for therapists, blogs, and articles in your area.
- **Emergency Calling Agent**  
  Integrated with Twilio to call for help in adverse mental health situations (e.g., suicidal thoughts).
- **Modern, Attractive Streamlit UI**  
  Clean, user-friendly interface with chat bubbles and sidebar info.
- **Agentic AI Architecture**  
  Modular, extensible code using LangGraph for advanced agent workflows.

## Demo

To run locally, follow the instructions below.  

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Cognicare
   ```

2. **Install dependencies**
   ```bash
   uv init
   uv venv --python 3.12
   venv/Scripts/activate
   uv sync
   ```

3. **Set up your API keys and secrets**
In Backend/config.py set up following credentials
     ```
     TWILIO_ACCOUNT_SID = "your_twilio_account_sid"
     TWILIO_AUTH_TOKEN = "your_twilio_auth_token"
     TWILIO_FROM_NUMBER = "your_twilio_phone_number"
     EMERGENCY_CONTACT = "your_emergency_contact_number"
     OPENAI_API_KEY = "your_openai_api_key "
     ```

4. **Run the app**
   ```bash
   uv run streamlit run frontend.py
   ```
   In new terminal
   ```bash
   uv run backend/main.py
   ```

## Project Structure

```
frontend.py                  # Streamlit UI
main.py                      # App entry point
backend/
    main.py                  # FastAPI backend
    ai_agent.py              # Agentic AI logic (LangGraph, tools)
    config.py                # Configuration and secrets
    tools.py                 # Tool integrations (Ollama, DuckDuckGo, Twilio)
pyproject.toml               # Project dependencies
README.md
```

## How it Works

- **Agentic AI Core:**  
  The backend uses LangGraph to orchestrate an agent with three main tools:
  1. **Ollama MedGamma Model:**  
     Provides specialized, empathetic mental health guidance.
  2. **Therapist Finder:**  
     Uses DuckDuckGo to search for therapists, blogs, and articles near the user’s location.
  3. **Emergency Calling Agent:**  
     Integrates with Twilio to place a call to a trusted contact or helpline if the user expresses adverse mental health symptoms (e.g., suicidal thoughts).

- **Frontend:**  
  The Streamlit UI offers a modern chat experience, with chat bubbles, sidebar info, and a responsive layout.

## Customisation

- **Add More Tools:**  
  Extend `backend/tools.py` to add new agent tools (e.g., journaling, mood tracking).
- **Change Model or Prompts:**  
  Swap out the Ollama model or tweak prompts for different guidance styles.
- **UI Tweaks:**  
  Edit `frontend.py` for branding, colors, or layout changes.

## License

Mozilla Public License Version 2.0

## Contact

For questions or feedback, please contact [Ritik Suri] at [Ritik1704@gmail.com](mailto:Ritik1704@gmail.com).