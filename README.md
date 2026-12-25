# Travel Assistant with Conversation Memory

## Project Overview

This project demonstrates how to build an AI-powered travel assistant that maintains a consistent personality and remembers previous interactions within an active conversation.

The assistant acts as a friendly, budget-conscious travel consultant. It provides affordable travel recommendations and uses information shared in earlier messages to make relevant suggestions.

## Objectives

- Define an AI assistant's role using a system prompt.
- Implement conversation memory to retain previous exchanges.
- Maintain contextual awareness across multiple user messages.
- Test the assistant's ability to recall previous information.
- Understand how conversation history affects AI responses.

## Technologies Used

- **Python:** Main programming language.
- **Google Gemini API:** Provides the AI model.
- **Google GenAI SDK:** Handles communication with the Gemini API.
- **python-dotenv:** Loads environment variables securely.

## Project Structure

```text
travel-assistant/
│
├── chat_memory.py
├── .env
├── .gitignore
└── README.md
```

## Features

### 1. System Persona

The assistant is configured with a system prompt that defines its role as a helpful and budget-friendly travel consultant.

### 2. Conversation Memory

The application uses Gemini's chat session to maintain conversation history. This allows the assistant to recall details such as:

- Previously mentioned travel destinations.
- User's travel budget.
- Earlier preferences and requests.

### 3. Contextual Responses

The assistant uses previously shared information to provide relevant recommendations without requiring the user to repeat details.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd travel-assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install google-genai python-dotenv
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your Gemini API key.

### Step 5: Run the Application

```bash
python chat_memory.py
```

## Testing the Assistant

The assistant was tested using a multi-turn conversation:

1. The user asked for affordable destinations in Spain.
2. The assistant recommended Valencia, Granada, and Seville.
3. The user provided a budget of €800.
4. The assistant recommended Granada based on the destination and budget.
5. The user requested another recommendation within the same budget.
6. The assistant suggested Valencia while retaining the previous context.

## Reflection

**Did the assistant stay in its role?**

Yes. It consistently maintained its role as a budget-friendly travel consultant.

**Did it correctly remember past details?**

Yes. It remembered the user's interest in Spain and the €800 budget when responding to follow-up questions.

**What happens if memory is cleared or reset?**

The assistant loses access to the previous conversation history. However, its system persona remains active as long as the system instructions are provided in the new session.

## Limitations

- Conversation history is maintained within the active chat session.
- Previous conversations are not automatically restored after restarting the application.
- Persistent memory would require storing conversation history in a database.

## Conclusion

This project demonstrates how system prompts and conversation memory can be combined to build a context-aware AI assistant. It provides a practical introduction to conversational AI development and the use of large language models in interactive applications.
