# Telegram Bot

## Installation

### 1. Create Virtual Environment

**Unix/Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install aiogram httpx python-dotenv aiocache
```

### 3. Configuration

Create `.env` file in the project root:

```env
BOT_TOKEN=your_bot_token_here
POSTS_USER_ID=2
MAX_POSTS_PER_USER=3
```

Get your bot token from [@BotFather](https://t.me/botfather) on Telegram.

## Running

**Unix/Linux/macOS:**
```bash
python3 main.py
```

**Windows:**
```cmd
python main.py
```

## Commands

- `ping` - Check bot status
- `posts` - Get posts from API

## Project Structure

```
.
├── main.py          # Entry point
├── bot.py           # Bot handlers and router
├── utils.py         # API utilities
├── settings.py      # Configuration
├── requirements.txt # Dependencies
└── .env             # Environment variables
```