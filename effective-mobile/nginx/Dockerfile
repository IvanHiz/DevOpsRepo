FROM nginx:alpine

# Удаляем дефолтный конфиг
RUN rm -f /etc/nginx/conf.d/default.conf

# Создаём папки и pid файл как root
RUN mkdir -p /var/cache/nginx /run /var/log/nginx && \
    touch /run/nginx.pid && \
    chown -R nginx:nginx /var/cache/nginx /run /var/log/nginx /run/nginx.pid

# Копируем конфиг и даём права
COPY nginx.conf /etc/nginx/nginx.conf
RUN chown nginx:nginx /etc/nginx/nginx.conf

# Меняем пользователя
USER nginx
