import google.generativeai as genai

# Add your Gemini API key
genai.configure(api_key="AIzaSyBeNMb6IP6WKTmnWsrsV_t-gWh1te6bBD8")

# Updated model
model = genai.GenerativeModel("gemini-1.5-flash")

def ask_llm(question, nutrition):

    prompt = f"""
    You are a nutrition analysis assistant.

    Product nutrition data:
    {nutrition}

    User question:
    {question}

    Compare nutrient values with recommended daily intake:

    Sugar: 25g/day
    Sodium: 2300mg/day
    Calcium: 1000mg/day
    Fat: 70g/day

    Give a short clear answer.
    """

    response = model.generate_content(prompt)

    return response.text