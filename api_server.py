from flask import Flask, jsonify, request
import json
import os
from datetime import datetime

app = Flask(__name__)

# Файл где хранятся наши данные
DATA_FILE = 'church_data.json'

# Функция прочитать данные из файла
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"events": [], "users": []}

# Функция сохранить данные в файл
def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# Маршрут чтобы получить все события
@app.route('/api/events', methods=['GET'])
def get_events():
    data = load_data()
    return jsonify(data['events'])

# Маршрут чтобы добавить новое событие
@app.route('/api/events', methods=['POST'])
def add_event():
    data = load_data()
    
    new_event = {
        "id": len(data['events']) + 1,
        "date": request.json['date'],
        "title": request.json['title'],
        "location": request.json['location'],
        "type": request.json.get('type', 'event'),
        "created_at": datetime.now().isoformat()
    }
    
    data['events'].append(new_event)
    save_data(data)
    
    return jsonify({"status": "success", "event": new_event})

if __name__ == '__main__':
    print("🚀 API сервер запущен! Посредник готов к работе!")
    print("📍 Адрес: http://localhost:5000")
    print("📍 Нажми Ctrl+C чтобы остановить")
    app.run(debug=True)
