#!/usr/bin/env python3
"""
Main interface for the KFF.org chatbot.
Run this script to interact with the chatbot via command line.
"""

import sys
from chatbot import KFFChatbot


def print_banner():
    """Print welcome banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║           KFF.org Chatbot - Health Policy Q&A                 ║
║         All responses sourced from KFF.org content            ║
╚═══════════════════════════════════════════════════════════════╝
"""
    print(banner)
    print("Ask questions about health policy, healthcare data, and related topics.")
    print("Every answer is backed by citations to KFF.org sources.\n")
    print("Commands:")
    print("  - Type your question and press Enter")
    print("  - Type 'quit' or 'exit' to end the session")
    print("  - Type 'help' for more information\n")


def print_help():
    """Print help information"""
    help_text = """
KFF.org Chatbot Help:

This chatbot answers questions using ONLY information from KFF.org (Kaiser Family Foundation).

Features:
  - Every sentence is backed by KFF.org sources
  - Citations are provided with each response [1][2] etc.
  - Sources are listed at the end of each response

Example questions:
  - "What are the latest trends in health insurance coverage?"
  - "How does Medicare work?"
  - "What are the key provisions of the Affordable Care Act?"
  - "What data is available on prescription drug costs?"

Note: The chatbot can only answer based on what's available on KFF.org.
If no relevant sources are found, it will let you know.
"""
    print(help_text)


def main():
    """Main function to run the chatbot interface"""
    print_banner()

    # Initialize chatbot
    try:
        chatbot = KFFChatbot()
    except ValueError as e:
        print(f"Error: {e}")
        print("\nPlease set your ANTHROPIC_API_KEY environment variable:")
        print("  export ANTHROPIC_API_KEY='your-api-key-here'")
        sys.exit(1)
    except ImportError as e:
        print(f"Error: {e}")
        sys.exit(1)

    # Main chat loop
    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            # Handle commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nThank you for using KFF.org Chatbot. Goodbye!")
                break

            if user_input.lower() == 'help':
                print_help()
                continue

            # Process question
            print("\nKFF Bot: ", end="", flush=True)
            response = chatbot.chat(user_input)
            print(response)

        except KeyboardInterrupt:
            print("\n\nThank you for using KFF.org Chatbot. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again or type 'quit' to exit.")


if __name__ == "__main__":
    main()
