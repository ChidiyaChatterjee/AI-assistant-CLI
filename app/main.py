from app.assistant import Assistant
from app.config import APP_NAME, MODEL_NAME, API_KEY


ob = Assistant(API_KEY, MODEL_NAME, APP_NAME)

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print(f"Asistant: Goodbye!")
        break
    elif user_input=="":
        continue
    else:
        
        response = ob.respond(user_input)
        print(f"Assistant: {response}")

