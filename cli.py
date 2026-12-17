from assistant.services.graph import run

def main():
    """Run the command-line interface."""
    print("DocuRetriever AI")
    print("Ask questions about your documents.")
    print("Type 'exit' to quit.\n")

    chat_history = []

    while True:
        question = input("You: ").strip()

        if question == "exit":
            break

        if not question:
            continue

        try:
            # Run the LangGraph workflow and get the answer
            answer = run(question, chat_history)
            print(f"\nAssistant: {answer}\n")

            # Add the exchange to the conversation history.
            chat_history.append(f"You: {question}")
            chat_history.append(f"Assistant: {answer}")

        except Exception as error:
            print(f"\nError: {error}")

if __name__ == "__main__":
    main()