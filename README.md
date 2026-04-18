# L.U.M.I.N.O.U.S AI Assistant

A voice-controlled AI assistant built with Python, using Groq API for AI responses and speech recognition.

## Features

- Voice command recognition
- AI chat using Groq's Llama model
- Open websites and applications
- Tell time
- Save conversation history

## Setup

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd Luminous
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the root directory and add your Groq API key:
   ```
   gROQ_API_KEY=your_groq_api_key_here
   ```
   Get your API key from [Groq Console](https://console.groq.com/).

4. Run the assistant:
   ```bash
   python L.U.M.I.N.O.U.S.py
   ```

## Usage

The assistant listens for voice commands continuously. Speak clearly into your microphone.

### Supported Commands

#### Website Opening

#### Application Opening

#### Other Commands
- "Play Music" (opens a YouTube music video)
- "What time is it?" or "Time" (tells current time)

#### AI Chat
For any unrecognized command, the assistant will use AI to respond. Ask questions like:
- "What's the weather today?"
- "Tell me a joke"
- "Explain quantum physics"

#### Exit
- Say "exit" to quit the assistant.

### Tips
- Ensure your microphone is working and not muted.
- Speak naturally but clearly.
- Conversations are saved in the `AI/` folder for reference.
- The assistant uses Windows speech synthesis for responses.

## Requirements

- Python 3.7+
- Microphone for voice input
- Windows (due to win32com for speech synthesis)

