import google.generativeai as genai
import os

API_KEY = "AIzaSyD9ng6okOfHZd5SbVvV5sFzpOCWwxdb8r8"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# Store conversation history
chat = model.start_chat(history=[])


def get_gemini_reply(message: str) -> str:
    response = chat.send_message(message)
    return response.text


def extract_crop_values(text: str):
    """
    Extract N, P, K, temperature, humidity, pH, rainfall from natural language
    """
    prompt = f"""
Extract soil and climate values from the following message.

Message:
{text}

Return ONLY 7 numbers in this exact order:
N, P, K, temperature, humidity, pH, rainfall

If values are not clearly present, return ONLY the word:
NONE
"""
    response = model.generate_content(prompt).text.strip()

    if "NONE" in response.upper():
        return None

    numbers = re.findall(r"[-+]?\d*\.?\d+", response)

    if len(numbers) != 7:
        return None

    return list(map(float, numbers))


def explain_crop(crop, N, P, K, temp, humidity, ph, rainfall):
    prompt = f"""
You are an agriculture expert.

Crop predicted: {crop}

Soil and climate conditions:
- Nitrogen: {N}
- Phosphorus: {P}
- Potassium: {K}
- Temperature: {temp} °C
- Humidity: {humidity} %
- pH: {ph}
- Rainfall: {rainfall} mm

Explain clearly why this crop is suitable.
Use simple language.
"""
    response = model.generate_content(prompt)
    return response.text