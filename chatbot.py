def chatbot():
    print("Hello! I am a simple bot. Type 'bye' to exit.")
    
    # A dictionary of keywords and their responses
    responses = {
        "hello": "Hi there! How can I help you?",
        "how are you": "I'm just a bunch of code, but I'm doing great! How about you?",
        "name": "I am PyBot, your virtual assistant.",
        "bye": "Goodbye! Have a great day!"
    }

    while True:
        # Get user input and convert to lowercase for easier matching
        user_input = input("You: ").lower()

        # Check if user wants to exit
        if user_input == "bye":
            print("Bot: Goodbye!")
            break

        # Search for a response or provide a default one
        found = False
        for key in responses:
            if key in user_input:
                print(f"Bot: {responses[key]}")
                found = True
                break
        
        if not found:
            print("Bot: I'm sorry, I don't understand that.")
