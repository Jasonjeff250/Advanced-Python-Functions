#a simple chatbot in python
print("🤖Chatbot: Hello! I am PyChat! Your simple chatbot.")
print("🤖Chatbot: How can I help? Type exit to close the chat.")
while True:
    user_input=input("👤You:").lower().strip()
    if user_input=="hello":
        print("🤖Chatbot: Hello, nice to meet you.")
    elif user_input=="what is your name":
        print("🤖Chatbot: My name is PyChat")
    elif user_input=="how old are you":
        print("🤖Chatbot: I am immortal, my age is indefinite.")
    elif user_input=="exit":
        print("Exiting......")
        exit()
    else:
        print("🤖Chatbot: Sorry, I don't understand yet.")