from app.assistant import Assistant


def main():
    from app.config import APP_NAME, MODEL_NAME, API_KEY

    ob = Assistant(API_KEY, MODEL_NAME, APP_NAME)

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            print(f"{APP_NAME}: Goodbye!")
            break
        elif user_input=="":
            continue
        else:
            response = ob.respond(user_input)
            print(f"{APP_NAME}: {response}")

if __name__ == "__main__":
    main()