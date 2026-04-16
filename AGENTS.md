# AI Usage Documentation

## Overview
This project was developed with the assistance of GitHub Copilot (powered by Grok Code Fast 1), an AI programming assistant. The AI was used throughout the development process to help design, implement, and test the Personal Finance Tracker CLI application.

## How AI Helped
- **Code Generation**: The AI assisted in writing the core logic for the FinanceTracker class, including methods for adding income/expenses, calculating balance, and saving/loading data from JSON.
- **CLI Implementation**: Helped structure the argparse-based command-line interface in app.py, including subcommands and argument parsing.
- **Testing**: Generated comprehensive unit tests using pytest, covering various scenarios including edge cases and error handling.
- **Documentation**: Assisted in writing the README.md with clear descriptions, installation instructions, usage examples, and limitations.
- **Project Structure**: Provided guidance on organizing the code into separate modules (finance.py for logic, app.py for CLI) and setting up the test file.

## Where AI Steered Wrong
- Initially suggested using a more complex data structure, but I simplified it to a list of transactions for better clarity and ease of testing.
- AI proposed additional features like transaction IDs, but I kept the scope minimal as per the project requirements.

## What I Learned
- AI is excellent for rapid prototyping and generating boilerplate code, but human oversight is crucial for keeping the project focused and maintainable.
- When using AI, it's important to understand and verify the generated code rather than blindly accepting it.
- AI can help with testing strategies, but I need to ensure tests cover real behavior and edge cases.
- Documentation benefits greatly from AI assistance, but the final wording should reflect my understanding of the project.

## Collaboration Approach
I used the AI as a co-pilot: providing high-level requirements and letting it generate code, then reviewing, modifying, and integrating the suggestions. This allowed for faster development while ensuring the code met the project's goals and quality standards.