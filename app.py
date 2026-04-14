from flask import Flask, render_template, request, jsonify
import time
from flask_cors import CORS
app = Flask(__name__)
CORS(app) # Это разрешит вашему сайту общаться с сервером

app = Flask(__name__)

# Имитация базы данных пользователей и их дел
db = {
    "users": {},
    "cases": []
}

@app.route('/')
def index():
    # Здесь мы будем отдавать ваш index.html
    return "Сервер запущен! ИИ-агент готов к работе."

@app.route('/api/start_case', methods=['POST'])
def start_case():
    data = request.json
    user_issue = data.get('issue')
    
    # Имитация работы ИИ-агента
    new_case = {
        "id": len(db["cases"]) + 1,
        "issue": user_issue,
        "status": "Анализ законодательства",
        "progress": 20
    }
    db["cases"].append(new_case)
    
    return jsonify({"message": "Дело создано в личном кабинете", "case": new_case})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
