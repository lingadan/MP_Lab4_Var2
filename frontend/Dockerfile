# frontend/Dockerfile
FROM nginx:alpine

# Удаляем дефолтный конфиг
RUN rm /etc/nginx/conf.d/default.conf

# Кладём наш конфиг
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Кладём статические файлы
COPY . /usr/share/nginx/html

EXPOSE 80