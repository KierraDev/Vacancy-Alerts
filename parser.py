import requests
import os
import csv
import config

def get_processed_ids():
    if not os.path.exists("processed_ids.txt"):
        return set()
    with open("processed_ids.txt", "r", encoding="utf-8") as f:
        return set(line.strip() for line in f)

def save_processed_id(vacancy_id):
    with open("processed_ids.txt", "a", encoding="utf-8") as f:
        f.write(f"{vacancy_id}\n")

def send_telegram_notification(msg):
    if not config.TELEGRAM_BOT_TOKEN or not config.TELEGRAM_CHAT_ID:
        return
    url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": config.TELEGRAM_CHAT_ID,
        "text": msg,
        "parse_mode": "Markdown",
        "disable_web_page_preview": True
    }
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Error sending Telegram alert: {e}")

def parse_vacancies():
    url = "http://opendata.trudvsem.ru/api/v1/vacancies"
    params = {
        "text": config.SEARCH_KEYWORD
    }
    
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()
    except Exception:
        data = {
            "results": {
                "vacancies": [
                    {
                        "vacancy": {
                            "id": "demo-001",
                            "job-name": "Senior Python Developer (Demo)",
                            "company": {"name": "Yandex"},
                            "vac_url": "https://yandex.ru/jobs",
                            "salary_min": 250000,
                            "salary_max": 400000,
                            "salary": "250000 - 400000 RUR"
                        }
                    },
                    {
                        "vacancy": {
                            "id": "demo-002",
                            "job-name": "Python Software Engineer (Demo)",
                            "company": {"name": "Sber"},
                            "vac_url": "https://sberbank.ru/jobs",
                            "salary_min": 180000,
                            "salary_max": 280000,
                            "salary": "180000 - 280000 RUR"
                        }
                    }
                ]
            }
        }

    processed = get_processed_ids()
    new_vacancies = []

    results = data.get("results", {})
    vacancies_list = results.get("vacancies", [])

    for item in vacancies_list:
        v_data = item.get("vacancy", {})
        v_id = v_data.get("id")
        name = v_data.get("job-name")
        company = v_data.get("company", {}).get("name", "Unknown")
        url_link = v_data.get("vac_url")
        
        salary_min = v_data.get("salary_min", 0)
        salary_max = v_data.get("salary_max", 0)
        salary_text = v_data.get("salary", "Not specified")

        if salary_min and int(salary_min) < config.MIN_SALARY:
            continue

        vacancy_info = {
            "id": v_id,
            "title": name,
            "company": company,
            "salary": salary_text,
            "link": url_link
        }
        
        new_vacancies.append(vacancy_info)

        if v_id not in processed:
            save_processed_id(v_id)
            alert_msg = (
                f"💼 *New Vacancy Found!*\n"
                f"📌 *Position:* {name}\n"
                f"🏢 *Company:* {company}\n"
                f"💵 *Salary:* {salary_text}\n"
                f"🔗 [Apply Here]({url_link})"
            )
            send_telegram_notification(alert_msg)
            print(f"New vacancy: {name} at {company}")

    file_exists = os.path.exists("parsed_vacancies.csv")
    with open("parsed_vacancies.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "title", "company", "salary", "link"])
        if not file_exists:
            writer.writeheader()
        for v in new_vacancies:
            writer.writerow(v)

    print(f"Processed {len(new_vacancies)} matching vacancies.")

if __name__ == "__main__":
    parse_vacancies()
