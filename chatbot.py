
print("============================================")
print("          PYTHON AI CHATBOT")
print("============================================")

name = input("\nEnter your name: ")

print("\nWelcome", name + "!")
print("Ask me anything. Type 'exit' to quit.")

while True:
    question = input("\n" + name + ": ")

    if question.lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    elif "generative ai" in question.lower():
        print("\nAI:")
        print("Generative AI is a type of artificial")
        print("intelligence that creates new content")
        print("such as text, images, audio and code.")

    elif "applications" in question.lower():
        print("\nAI:")
        print("1. AI chatbots")
        print("2. Image generation")
        print("3. Code generation")

    else:
        print("\nAI: Sorry, I don't know the answer.")
