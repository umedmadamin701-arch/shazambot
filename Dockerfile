FROM python:3.10-slim

# Насби ffmpeg, aria2 ва вобастагиҳои системавӣ
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ffmpeg \
        aria2 \
        && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Аввал requirements.txt-ро нусхабардорӣ кунед (барои cache-и беҳтар)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Баъди ҳамаи файли лоиҳаро нусхабардорӣ кунед
COPY . .

# Каталогҳо барои файлҳои корбар ва сурудҳо
RUN mkdir -p songs user_files

# Render порти $PORT медиҳад. Бот дар реҷаи webhook кор мекунад.
EXPOSE $PORT

# Оғози бот дар реҷаи webhook
CMD python main.py -w --port=${PORT:-8000}
