# Line 1: Initialize the continuous digital interaction loop
while True:

    # Line 2: Collect the raw string input from the user prompt
    raw_input = input('You: ')
    
    # Line 3: Sanitize and normalize the input text to ensure reliable matching
    clean_input = raw_input.lower().strip()

    # Line 4: Check if user explicitly wants to trigger the exit sequence
    if clean_input == "exit" or clean_input == "quit" or clean_input == "bye":
        # Line 5: Output a friendly closing confirmation to the console
        print("Chatbot: Goodbye! Have a great day ahead.")
        # Line 6: Terminate the loop structure cleanly
        break

    # Line 7: Match basic variations of welcome greetings
    elif clean_input == "hello" or clean_input == "hi" or clean_input == "hey":
        # Line 8: Return a deterministic welcome response
        print("Chatbot: Hello! I am a rule-based AI assistant. How can I help you today?")

    # Line 9: Match engineering queries about the system architecture
    elif clean_input == "what are you" or clean_input == "explain your design":
        # Line 10: State the blueprint design rule
        print("Chatbot: I am built on a deterministic 'White Box' IPO architecture using explicit logic.")

    # Rule D: The Deterministic Fallback
    else:
        # Line 11: Safely handle any unknown or random user entries
        print("Chatbot: I am sorry, I do not understand that command. Please try saying 'hello' or 'explain your design'.")