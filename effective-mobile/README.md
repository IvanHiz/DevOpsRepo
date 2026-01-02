
## Effective-Mobile-Task
Простое веб-приложение, которое показывает "Hello from Effective Mobile!" в браузере.

## Как запустить?

### Нужно установить:
- Docker
- Docker Compose

# Клонируй репозиторий

# Перейди в папку проекта

# Запустить
```bash
docker-compose up --build (или с ключем -d для фонового режима)
```

## Проверка работы

### Основной функционал
```bash
curl http://localhost
```
- ответ: Hello from Effective Mobile!

### Смотрим что 8080 порт не доступен
```bash
curl http://localhost:8080
```
### Смотрим от какого пользователя запускаются контейнеры
```bash
docker exec effective-backend whoami
docker exec effective-nginx whoami
```
### Смотрим от какого пользователя запущены процессы
```bash
docker exec effective-nginx ps aux | head -5
docker exec effective-backend ps aux | head -5
```

## Архитектура и как это работает 

### 1. Backend (Python HTTP-сервер)
- Простой HTTP-сервер на Python (http.server)
- Отвечает на запрос `/` текстом: "Hello from Effective Mobile!"
- Слушает порт 8080 внутри Docker-сети
- Не публикует порт наружу

### 2. Nginx (reverse proxy)
- Официальный образ nginx:alpine
- Принимает HTTP-запросы на порт 80
- Проксирует запросы на backend-сервис
- Использует отдельный конфигурационный файл nginx.conf

### 3. Docker
- **Backend**: отдельный Dockerfile, приложение запускается при старте контейнера
- **Nginx**: стандартный образ, конфигурация подключается через volume

### 4. Docker Compose
- Поднимает два сервиса: backend и nginx
- Настраивает сетевое взаимодействие между ними
- Пробрасывает только порт 80 nginx на хост
- Задаёт имена контейнерам: effective-backend, effective-nginx
- Создаёт отдельную Docker-сеть app-network

## Структура проекта
```
effective-mobile/
├── backend/                  # Python приложение
│   ├── Dockerfile            # сборка Python образа
│   └── app.py                # Python HTTP-сервер (порт 8080)
├── nginx/                    # Каталог для Nginx
│   ├── Dockerfile            # сборка Nginx образа 
│   └── nginx.conf            # конфиг Nginx reverse proxy
├── docker-compose.yml        # Настройка всех сервисов
├── .env                      # Переменные (опционально) без них тоже работает
├── .gitignore                # Игнорируемые файлы
└── README.md                 # документация
```

##🛠Использованные технологии

- **Python 3.9.25** - HTTP сервер (стандартная библиотека http.server)
- **Nginx 1.29.4** - reverse proxy (официальный образ Alpine)
- **Docker 20.10.24** - контейнеризация приложений
- **Docker Compose 1.29.2** - оркестрация контейнеров
- **Alpine Linux** - минималистичные базовые образы


