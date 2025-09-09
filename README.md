# OpenAI API Chatbot Python

A simple console-based chatbot using OpenAI's API, created by **Sergie Code**.

## Features

- 🤖 Interactive console chat with OpenAI's GPT models
- 💬 Maintains conversation history for context
- ⚡ Simple and clean interface
- 🔧 Easy to configure and use

## Setup

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your environment variables:
   - Copy `.env.template` to `.env`:
     ```bash
     copy .env.template .env
     ```
   - Edit the `.env` file and add your actual OpenAI API key:
     ```
     OPENAI_API_KEY=your_actual_openai_api_key_here
     ```

4. Run the chatbot:
   ```bash
   python chat_bot.py
   ```

## Usage

- Type your messages to chat with the AI
- Type `quit`, `exit`, or `bye` to end the conversation
- Press `Ctrl+C` to force quit

## Configuration

The chatbot uses the following OpenAI settings:
- **Model**: `gpt-3.5-turbo`
- **Max Tokens**: 1000
- **Temperature**: 0.7

You can modify these settings in the `send_message` method of the `OpenAIChat` class.

## Requirements

- Python 3.7+
- OpenAI API key
- Internet connection

## About the Creator

Created by **Sergie Code** - Software Engineer & Programming Educator

### Connect with Sergie:
- 📸 **Instagram**: [https://www.instagram.com/sergiecode](https://www.instagram.com/sergiecode)
- 🧑🏼‍💻 **LinkedIn**: [https://www.linkedin.com/in/sergiecode/](https://www.linkedin.com/in/sergiecode/)
- 📽️ **YouTube**: [https://www.youtube.com/@SergieCode](https://www.youtube.com/@SergieCode)
- 😺 **GitHub**: [https://github.com/sergiecode](https://github.com/sergiecode)
- 👤 **Facebook**: [https://www.facebook.com/sergiecodeok](https://www.facebook.com/sergiecodeok)
- 🎞️ **TikTok**: [https://www.tiktok.com/@sergiecode](https://www.tiktok.com/@sergiecode)
- 🕊️ **Twitter**: [https://twitter.com/sergiecode](https://twitter.com/sergiecode)
- 🧵 **Threads**: [https://www.threads.net/@sergiecode](https://www.threads.net/@sergiecode)

## Contributing

Feel free to fork this project and submit pull requests for any improvements!
