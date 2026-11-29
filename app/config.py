import os
from dotenv import load_dotenv
import json

# Бор кардани тағйиротиҳои муҳити атроф аз файли .env
load_dotenv()

class Config:
    DATABASE_URL = os.getenv("DATABASE_URL")
    SECRET = os.getenv("SECRET")
    TOKEN = os.getenv("TOKEN")

    # Идоракунии иҷозати боргирӣ аз манбаъҳои умумӣ/каммаъруф
    IS_GENERIC_URL_OK = False

    # Маҳдудияти ҳаҷми файл (ба МБ) - барои ғайрифаъол кардан 0 гузоред
    DOWNLOAD_VIDEO_SIZE_IN_MB = 20  # Ҳадди аксар 20 МБ
    DOWNLOAD_VOICE_SIZE_IN_MB = 5
    DOWNLOAD_URL_SIZE_IN_MB = 40

    # Танзимотиҳои API-и Telegram
    BASE = "api.telegram.org"
    WEBHOOK_URL = ""  # Мисол: https://yourdomain.com/webhook
    WEBHOOK_PATH = ""  # Мисол: /webhook
    
    # Файли аудои ҷойгиркунанда барои ҳолати боргирӣ
    LOADING_SONG = "https://s3.filebin.net/filebin/c08376ec0ac682f9575943f68e78dcf61f5a9c9d6b3bc9f9ccb3420a72a53f63/0f0217efbd0328b4c312f8bc31ffe13449d5f3bd401ed2533c3b56e7199b8f6f?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=7pMj6hGeoKewqmMQILjm%2F20250328%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20250328T233625Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&response-cache-control=max-age%3D60&response-content-disposition=filename%3D%22clear-silent-track.mp3%22&response-content-type=audio%2Fmpeg&X-Amz-Signature=dbefa68d24d1295f89e235e9b79ac43ab0706f53540a7a88a3a800e2b7848446"
    
    # Масир барои нигоҳдубонии cookies (агар лозим бошад)
    COOKIES_PATH = None
    
    # ID-и корбари администратори Telegram (барои идоракунии бот)
    ADMIN = 1000000  # ID-и воқеии администраторро гузоред

    # Бор кардани матнҳои пешфарзи посухи бот аз JSON
    with open(os.path.join("app", "data", "default_texts.json")) as f:
        DEFAULT_TEXTS = json.load(f)

config = Config()
