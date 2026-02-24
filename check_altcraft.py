import requests
import time
import json

BASE_URL = "https://mailsender...ru"           
API_TOKEN = "..."                               
DB_ID = 64                                             

def export_altcraft():
    payload = {
        "token": API_TOKEN,
        "source_type": "database",
        "source_id": DB_ID,
        "file_format": "csv"
    }
    
    print("Запускаем экспорт...")
    r = requests.post(f"{BASE_URL}/api/v1.1/profiles/get_all", json=payload)
    task_id = r.json()["data"]["task_id"]
    print(f"   Task ID: {task_id}")

    print("Ждем завершения...")
    while True:
        r = requests.post(f"{BASE_URL}/api/v1.1/tasks/status", json={
            "token": API_TOKEN,
            "task_id": task_id
        })
        data = r.json()["data"]
        print(f"   Прогресс: {data['progress']}%")
        
        if data["status"] == "success":
            break
        time.sleep(5)
    
    url = data["result"]["urls"][0]
    download_url = f"{BASE_URL}{url}?token={API_TOKEN}"
    print(f"Скачиваем: {download_url}")
    
    r = requests.get(download_url)
    filename = f"export_{DB_ID}.csv"
    with open(filename, "wb") as f:
        f.write(r.content)
    
    print(f"Файл: {filename}")

if __name__ == "__main__":
    export_altcraft()