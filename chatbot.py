def chatbot():
    """A simple rule-based chatbot with a concise dictionary lookup."""
    responses = {
        "hello": "Hi there!",
        "how are you": "I'm fine, thanks!",
        "bye": "Bye,Have a good day",
    }

    print("Chatbot: Hi! I am a simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        # Use .get() to find the response or use a default message
        response = responses.get(user_input, "Sorry, I don't understand that.")

        print(f"Chatbot: {response}")

        if user_input == "bye":
            break


if __name__ == "__main__":
    chatbot()
