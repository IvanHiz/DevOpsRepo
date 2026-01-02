# Импортируем модули для создания HTTP сервера
from http.server import HTTPServer, BaseHTTPRequestHandler

# Создаём класс для обработки HTTP запросов
class SimpleHandler(BaseHTTPRequestHandler):
    
    # Этот метод вызывается при каждом GET запросе
    def do_GET(self):
        # Если запрос идёт на главную страницу "/"
        if self.path == '/':
            # Отправляем успешный ответ (код 200)
            self.send_response(200)
            # Указываем тип содержимого - обычный текст
            self.send_header('Content-type', 'text/plain')
            # Заканчиваем заголовки
            self.end_headers()
            # Отправляем текст "Hello from Effective Mobile!"
            self.wfile.write(b"Hello from Effective Mobile!")
        else:
            # Если запрос не на "/" - отправляем ошибку 404 (не найдено)
            self.send_response(404)
            self.end_headers()


# Создаём сервер, который слушает все IP-адреса на порту 8080
server = HTTPServer(('0.0.0.0', 8080), SimpleHandler)

# Запускаем сервер (будет работать пока не остановим)
server.serve_forever()
