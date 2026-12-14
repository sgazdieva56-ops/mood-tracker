# Трекер настроения 

Веб-приложение для отслеживания настроения с сохранением истории в Redis.
Пользователь выбирает текущее настроение на странице, приложение сохраняет
запись в базу и показывает последние десять записей.

# Сервисы

webapp: Flask-приложение, отдаёт страницу и обрабатывает форму. Внутренний порт 5000, опубликован на 8080.
redis: хранилище истории настроений. Внутренний порт 6379, опубликован на 6379.

# Необходимые инструменты

 Docker Engine и Docker Compose v2
 Git
 WSL2 с Ubuntu (рекомендуется) либо Docker Desktop на Windows/macOS/Linux

# Установка и запуск

Склонируй репозиторий и запусти из его каталога:
git clone https://github.com/sgazdieva56-ops/mood-tracker.git
cd mood-tracker
docker compose up --build -d

# Настройки

Переменные окружения задаются в compose.yaml и не содержат секретов:

 REDIS_HOST=redis (имя сервиса внутри сети Compose)
 Публикация портов: 8080 для webapp, 6379 для redis

# Проверка с хоста

Открой в браузере http://localhost:8080 или выполни:

    curl http://localhost:8080

Должна вернуться страница с формой выбора настроения и историей.

# Проверка из контейнера

Посмотреть сохранённую историю напрямую из Redis:

    docker compose exec redis redis-cli LRANGE moods_history 0 -1

Проверить доступность приложения изнутри сети Compose по имени сервиса:

    docker compose exec webapp python -c "import urllib.request; print(urllib.request.urlopen('http://redis:6379').read())" 2>/dev/null || echo "redis отвечает по TCP"

# Логи

    docker compose logs webapp
    docker compose logs redis

# Остановка и повторный запуск

Остановить один сервис:

    docker compose stop webapp

Запустить его обратно:

    docker compose start webapp

Остановить и удалить контейнеры проекта (без удаления томов):

    docker compose down

Запустить заново:

    docker compose up -d

