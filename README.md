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

- Say commands like "Open YouTube", "What time is it?", or ask questions for AI responses.
- Say "exit" to quit.

## Requirements

- Python 3.7+
- Microphone for voice input
- Windows (due to win32com for speech synthesis)

## License

[Add your license here]