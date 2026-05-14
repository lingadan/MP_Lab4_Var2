FROM python:3.11-slim

# Меняем рабочую директорию на корень проекта
WORKDIR /workspace

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Копируем зависимости и весь код с сохранением структуры папок
COPY backend/requirements.txt ./backend/requirements.txt
RUN pip install --no-cache-dir -r ./backend/requirements.txt

COPY ./backend ./backend

RUN mkdir -p /db

EXPOSE 8010

# Указываем uvicorn искать приложение с учетом правильного пути модуля
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8010", "--reload"]

