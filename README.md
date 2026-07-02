# Vacancy Parser & Alerts

A Python-based vacancy parser that polls the open public API of **Trudvsem** (the official "Work in Russia" portal), filters results by minimum salary, tracks processed listings to prevent duplicates, and sends instant Markdown notifications via a Telegram bot.

## Features

- **Live Vacancy Search:** Queries `opendata.trudvsem.ru` for job listings using keywords.
- **Fail-safe Demo Mode:** Features a built-in local fallback dataset to ensure smooth demo execution during remote API server timeouts or downtime.
- **Duplicate Prevention Cache:** Automatically stores processed vacancy IDs in `processed_ids.txt` to guarantee alerts are sent only once.
- **Telegram Notification System:** Automatically sends formatted Markdown job descriptions (Title, Company, Wage, Apply Link) to a specified Telegram channel or group.
- **CSV Data Logging:** Saves matched vacancies to a localized `parsed_vacancies.csv` spreadsheet for analysis.

## Tech Stack

- **Language:** Python 3.8+
- **HTTP Requests:** `requests`
- **Environment:** `python-dotenv`

## Getting Started

### Installation

1. Navigate to the `vacancy_parser` directory.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - **Windows:**
     ```powershell
     .\.venv\Scripts\activate
     ```
   - **Linux / macOS:**
     ```bash
     source .venv/bin/activate
     ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Configuration

1. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and set your search parameters:
   ```env
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   TELEGRAM_CHAT_ID=your_chat_id_here
   SEARCH_KEYWORD=Python
   MIN_SALARY=100000
   ```
   *(If `TELEGRAM_BOT_TOKEN` or `TELEGRAM_CHAT_ID` are left empty, the parser will output matches to the console and save them to CSV without sending Telegram alerts).*

### Run the Parser

Start the parser execution:
```bash
python parser.py
```
Upon completion, the matching listings will be appended to `parsed_vacancies.csv`.
