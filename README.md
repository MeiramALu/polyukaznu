# 🌱 SDG KazNU PolyU

Сайт, построеннный на Django + Vite + Tailwind CSS.

---

## 📋 Требования

| Инструмент | Минимальная версия | Рекомендуется |
|------------|-------------------|---------------|
| Python     | 3.10+             | 3.10+ (любая стабильная) |
| Node.js    | 18+               | 22+ (любая LTS) |
| npm        | 8+                | 10+ |

Проверка версий
```bash
python -V    # Python 3.10.11
node -v      # v22.11.0
npm -v       # 10.9.0
```

---

## 🚀 Быстрый старт

### 1. Клонирование репозитория
```bash
git clone <url-репозитория>
cd sdg_kaznu_polyu
```

### 2. Настройка Python
```bash
# Создать виртуальное окружение
python -m venv venv

# Активировать (Windows)
venv\Scripts\activate

# Активировать (Linux/macOS)
source venv/bin/activate

# Установить зависимости
pip install -r req.txt
```

### 3. Настройка Node.js
```bash
npm install
```

### 4. Настройка переменных окружения
```bash
# Создать файл .env
cp .env.example .env

# Открыть .env и заполнить:
# - SECRET_KEY (сгенерируй: https://djecrety.ir/)
# - DEBUG=True (для разработки)
# - ALLOWED_HOSTS=127.0.0.1,localhost
```

### 5. Инициализация базы данных
```bash
python manage.py migrate
python manage.py createsuperuser  # опционально
```

---

## 💻 Разработка

### Запуск проекта

**Нужно открыть 2 терминала:**

#### Терминал 1: Django-сервер
```bash
python manage.py runserver
```
→ Откроется на http://127.0.0.1:8000

#### Терминал 2: Vite (сборка фронтенда)
```bash
npm run dev
```
→ Запустится dev-сервер Vite с hot-reload

Теперь заходи на http://127.0.0.1:8000 и работай! Изменения в CSS/JS применяются автоматически.

---

## 📁 Структура проекта
```
sdg_kaznu_polyu/
├── core/                      # Основное Django-приложение
│   ├── static/
│   │   ├── dist/             # ⚠️ Генерируется автоматически (не трогать)
│   │   └── src/              # 📝 Исходники фронтенда
│   │       ├── css/
│   │       │   └── style.css # Tailwind стили
│   │       └── js/
│   │           └── main.js
│   ├── templates/            # Django-шаблоны
│   └── ...
├── sdg_kaznu_polyu/          # Настройки проекта
├── venv/                     # Виртуальное окружение Python
├── node_modules/             # Зависимости npm
├── .env                      # Переменные окружения (НЕ коммитится!)
├── manage.py
├── package.json
├── tailwind.config.js        # Настройки Tailwind
└── vite.config.js            # Настройки Vite
```

---

## 🎨 Работа с фронтендом

### Где писать код?

- **CSS**: `core/static/src/css/style.css`
- **JavaScript**: `core/static/src/js/main.js`
- **HTML**: `core/templates/*.html`

### Как работает Tailwind?

Просто используй классы в HTML:
```html
<button class="btn btn-primary">Кнопка</button>
```

Кастомные цвета проекта:
- `text-primary` / `bg-primary` → зелёный (#006B5B)
- `text-accent` / `bg-accent` → бордовый (#800020)

---

## 🛠️ Полезные команды
```bash
# Django
python manage.py makemigrations   # Создать миграции
python manage.py migrate           # Применить миграции
python manage.py createsuperuser   # Создать админа
python manage.py runserver         # Запустить сервер

# Vite
npm run dev      # Режим разработки
npm run build    # Сборка для продакшена
```

---

## ❓ Частые вопросы

<details>
<summary><strong>Не работают стили Tailwind</strong></summary>

1. Проверь, что `npm run dev` запущен
2. Открой http://127.0.0.1:8000 и проверь консоль браузера (F12)
3. Должны быть подключены скрипты с `localhost:5173`
</details>

<details>
<summary><strong>Ошибка "Port 5173 is already in use"</strong></summary>
```bash
# Останови старый процесс Vite (Ctrl+C) или измени порт в vite.config.js
```
</details>

<details>
<summary><strong>Ошибка "SECRET_KEY not found"</strong></summary>
```bash
# Создай .env файл и добавь:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# Скопируй результат в .env → SECRET_KEY=<результат>
```
</details>

---

## 📦 Деплой (для продакшена)
```bash
# 1. Собрать фронтенд
npm run build

# 2. Собрать статику Django
python manage.py collectstatic --noinput

# 3. Настроить .env:
# DEBUG=False
# ALLOWED_HOSTS=твой-домен.com

# 4. Запустить через gunicorn/nginx (не через runserver!)
```

---

## 🤝 Участие в разработке

1. Создай новую ветку: `git checkout -b feature/название`
2. Внеси изменения
3. Закоммить: `git commit -m "Описание изменений"`
4. Отправь: `git push origin feature/название`
5. Создай Pull Request
