import requests


class Assistant:
    def __init__(self, API_KEY, MODEL_NAME,APP_NAME):
        self.APP_NAME = APP_NAME
        self.API_KEY = API_KEY
        self.MODEL_NAME = MODEL_NAME

        self.session = requests.Session()
        self.session.headers.update({
            "x-goog-api-key": self.API_KEY,
            "Content-Type": "application/json",
        })

    def respond(self, message):
        URL = f"https://generativelanguage.googleapis.com/v1beta/models/{self.MODEL_NAME}:generateContent"
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": message}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 1024
            }
        }
        response = self.session.post(URL, json=payload, timeout=20)

        if response.status_code != 200:
            print("Status:", response.status_code)
            print("Response:", response.text)
            return "Sorry, Gemini is currently unavailable."
        
        data = response.json()
        candidates = data.get("candidates", [])
        if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                if parts and "text" in parts[0]:
                    return parts[0]["text"]

        return "No response received."
        # return f"My name is {self.name}. You said: {message}"

