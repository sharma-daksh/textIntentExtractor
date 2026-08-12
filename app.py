from src.parser import OSCommandParser


def main():
    parser = OSCommandParser()

    print("No-LLM OS Command NLP")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if text.lower() in {"exit", "quit"}:
            break

        if not text:
            continue

        result = parser.parse(text)

        print("\nStructured command:")
        print(result.to_json())
        print()


if __name__ == "__main__":
    main()
