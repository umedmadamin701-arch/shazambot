# 🎧 Боти Shazam-и Кушод (Ena Finder)
<div align="center">
    <img style="border-radius: 20px" src="https://i.ibb.co/gMD6XG54/Frame-69.jpg" alt="pic"/>
</div>

<h4 align="center">
🚀 Боти Telegram-и кушодасос, ки бо зеҳни сунъӣ кор мекунад ва сурудҳоро аз паёмҳои овозӣ, видеоҳо, пайвандҳои стримингӣ ва матнҳо мешиносад. Ин бот имкониятҳое дорад, ки аз ботҳои стандартии шинохти мусиқӣ монанди ShazamBot бартарӣ дорад.
</h4>

<div align="center">
    <img src="https://img.shields.io/badge/Python-3.10-306998?style=flat&logo=python&logoColor=white" alt="Python"/>
    <img src="https://img.shields.io/badge/Aiogram-3.x-00A9FF?style=flat&logo=telegram&logoColor=white" alt="Aiogram"/>
    <img src="https://img.shields.io/badge/SQLAlchemy-ORM-443E36?style=flat&logo=python&logoColor=white" alt="SQLAlchemy"/>
    <img src="https://img.shields.io/badge/PostgreSQL-12-336791?style=flat&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
    <img src="https://img.shields.io/badge/Tajik-Тоҷикӣ-blue?style=flat" alt="Tajik"/>
    <img src="https://img.shields.io/github/license/enalite/openshazambot?style=flat&logo=github&logoColor=white" alt="License"/>
</div>

## 🖼 Намуна
Ин тавр бот кор мекунад:

![Demo](https://i.ibb.co/XrGM2rx8/ezgif-3fd2ccf6c81ab2.gif)

> **Ҳозир кӯшиш кунед!** 👉 [t.me/EnaFinderBot](https://t.me/enafinderbot)  

---

## 🔥 Имкониятҳо дар як нигоҳ  

| Имконият | Тавсиф |
|---------|------------|
| 🎶 **Ҷустуҷӯи сурудҳо** | Сурудҳоро аз рӯи ном, матн ё сароянда ёбед. |
| 🎤 **Шинохти овозӣ** | Сурудҳоро аз паёмҳои овозӣ шинохтан. |
| 🎥 **Шинохти суруд аз видео** | Сурудро аз видео баровардан ва шинохтан. |
| 🔗 **Ҷустуҷӯ аз пайванди стримингӣ** | Маълумоти сурудро аз Spotify, Apple Music ва ғ. гирифтан. |
| 🌍 **Дастгирии 1500+ сайт** | Сурудҳоро аз ҳазорҳо сайт баровардан. |
| 📂 **Боргирии файл** | Файлҳои пурраи сурудро бо метамаълумот фиристодан. |
| 🎼 **Гирифтани матн** | Матни пурраи сурудҳоро гирифтан. |
| 📌 **Ҷустуҷӯи дохилӣ** | Дар дохили Telegram сурудҳоро ҷустуҷӯ кардан. |
| 🏆 **Панели администратор** | Танзимоти ботро бо интерфейси администратор идора кардан. |
| 🌎 **Чандзабона** | Зиёда аз 20 забонро бо матни қобили танзим дастгирӣ мекунад. |

---

## ⚡ Насби тез
Мехоҳед ботро худатон хост кунед? Ин қадамҳоро дунбол гиред:

```sh
# Анборро клон кунед  
git clone https://github.com/umedmadamin701-arch/shazambot.git  
cd shazambot  

# Муҳити виртуалӣ эҷод кунед (тавсия мешавад)  
python -m venv venv  
source venv/bin/activate  # Дар Windows истифода кунед: venv\\Scripts\\activate  

# Вобастагиҳоро насб кунед  
pip install -r requirements.txt

# FFmpeg-ро насб кунед (барои коркарди аудио лозим аст)
# Дар Debian/Ubuntu:
sudo apt update && sudo apt install ffmpeg

# Дар macOS (бо Homebrew):
brew install ffmpeg

# Дар Windows (scoop):
scoop install ffmpeg
```

## ⚙️ Танзимот

Пеш аз оғози бот, лозим аст, ки тағйиротиҳои муҳити атроф ва танзимоти базаи додаҳоро дуруст танзим кунед.

### 🛠 Пешшартҳо

#### Моделҳои базаи додаҳо

Шумо метавонед лоиҳаи базаи додаҳоро дар ин ҷо бубинед:

![Database Models](https://i.postimg.cc/pLRWpWMP/Diagram-1-1-1.jpg)

Боварӣ ҳосил кунед, ки яке аз базаҳои додаҳои дастгиришавандаро насб кардаед:

- **SQLite** (пешфарз, сабук, бе насб)
- **PostgreSQL**
- **MySQL / MariaDB**

Драйвери мувофиқи базаи додаҳоро насб кунед:

```sh
# SQLite (пешфарз, сабук, бе бастаи иловагӣ)
# Барои дастгирии асинхронии SQLite аз aiosqlite истифода кунед
pip install aiosqlite

# PostgreSQL (дастгирии асинхронӣ)
pip install asyncpg

# MySQL / MariaDB (дастгирии асинхронӣ)
pip install aiomysql
```

### 🌐 Тағйиротиҳои муҳити атроф

Тағйиротиҳои файли `.env`-ро дар каталоги асосӣ тағйир диҳед ва тағйиротиҳои лозимро муайян кунед:

```ini
# Пайванди URL ба базаи додаҳо
DATABASE_URL=sqlite+aiosqlite:///database.db  # Базаи додаҳои пешфарзи SQLite

# DATABASE_URL=postgresql+asyncpg://user:password@localhost/db_name
# DATABASE_URL=mysql+aiomysql://user:password@localhost/db_name

# Калиди махфии Webhook (барои ҳифз)
SECRET=your_webhook_secret

# Токени боти Telegram
TOKEN=your_bot_token_here
```

### ⚡ Танзимотиҳои иловагӣ

Файли `app/config.py` танзимотиҳои иловагиро барои танзими рафтори бот дар бар мегирад:

```python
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
    LOADING_SONG = "https://s3.filebin.net/..."
    
    # Масир барои нигоҳдубонии cookies (агар лозим бошад)
    COOKIES_PATH = None
    
    # ID-и корбари администратори Telegram (барои идоракунии бот)
    ADMIN = 1000000  # ID-и воқеии администраторро гузоред

    # Бор кардани матнҳои пешфарзи посухи бот аз JSON
    with open(os.path.join("app", "data", "default_texts.json")) as f:
        DEFAULT_TEXTS = json.load(f)

config = Config()
```

### ✏️ Танзими посухҳои бот

Барои тағйир додани посухҳои пешфарзи бот, файли `app/data/default_texts.json`-ро таҳрир кунед.
Ин файл луғатест, ки калидҳо коди забонро (масалан, `tg`, `en`, `fr`, `de`) нишон медиҳанд ва қиматҳо матни посухро нигоҳ медоранд.

> 🇹🇯 **Забони пешфарз: Тоҷикӣ (`tg`)**. Бот бо забони тоҷикӣ оғоз мешавад. Корбарон метавонанд забонро аз тугмаи 🌍 забон иваз кунанд.

---

## 🚀 Оғози бот

Пас аз анҷоми танзимот, шумо метавонед ботро дар реҷаи **Polling** ё **Webhook** оғоз кунед.

### 🔄 Реҷаи Polling

Танҳо иҷро кунед:

```sh
python main.py --polling
```

ё:

```sh
python main.py -p
```

### 🌍 Реҷаи Webhook

Барои реҷаи webhook, портро муайян кунед (пешфарз: 8000):

```sh
python main.py --webhook --port=8000
```

ё:

```sh
python main.py -w --port=8000
```

Шумо инчунин бояд проксии баръакс (масалан, **Nginx**) танзим кунед, ки трафики HTTPS-ро ба порти `8000` интиқол диҳад.

### 🛠 Аргументҳои фармон аз дастрас

| Аргумент      | Алиас | Тавсиф                           | Пешфарз  |
| ------------- | ----- | -------------------------------- | ------- |
| `--polling`   | `-p`  | Ботро дар реҷаи polling оғоз кунед | `False` |
| `--webhook`   | `-w`  | Ботро дар реҷаи webhook оғоз кунед | `False` |
| `--port=PORT` |       | Портро барои webhook муайян кунед | `8000`  |

Пас аз оғози бот, он пурра кор мекунад ва барои хидматрасонӣ ба корбарон омода аст. 🎵🔥


### 🔧 Мулоҳизаҳои ҷойгиркунии Webhook

**Реҷаи webhook танҳо барои ҷойгиркунӣ дар сервер мувофиқ аст**, на барои коркарди маҳаллӣ. Иҷрои бот бо webhook лозим аст:
- **Домени дастраси ҷамъиятӣ** (масалан, `https://yourdomain.com`).
- Сертификати SSL (Let's Encrypt ё провайдери тиҷоратӣ).
- **Проксии баръакс** (масалан, **Nginx**) барои идоракунии анҷоми SSL ва интиқоли трафики HTTPS ба порти `8000`.

Намунаи танзимоти Nginx:

```nginx
server {
    listen 443 ssl;
    server_name yourdomain.com;

    ssl_certificate /path/to/fullchain.pem;
    ssl_certificate_key /path/to/privkey.pem;

    location /webhook {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
    }
}
```

Пас аз оғози бот, он пурра кор мекунад ва барои хидматрасонӣ ба корбарон омода аст. 🎵🔥

## 🤝 Ҳиссагузорӣ  
Мо аз ҳиссагузорӣ истиқбол мекунем! Ин тавр кӯмак карда метавонед:  
- **Гузориш оиди хатоҳо**: Мушкилотро тавсиф кунед.  
- **Беҳтар кардани ҳуҷҷатгузорӣ**: Агар чизе ноаён бошад, таҳрирро пешниҳод кунед.  
- **Иловаи имкониятҳо**: Анборро fork кунед, тағйирот диҳед ва pull request фиристед.  


## 💰 Хайрия ва дастгирии инкишоф

Агар ин лоиҳа барои шумо фоиданок бошад ва мехоҳед дар инкишофи он кӯмак кунед, метавонед тавассути криптоасъор хайрия диҳед:

- **TON (The Open Network):** `UQCpNBn3dLdgRjy2NJW0yIDzJvVkloupRa2JyyeMgREcMEEq`

- **Solana (SOL):** `HYtZx7L1j4ZyvQXuJBUDhr1skYTDnLxNmAQ4y5cVwsGm`

- **Bitcoin (BTC):** `bc1qt3tlc0tuwqvwhvw46zm9cqwhpnrr7jyrd4ezu2`

- **Ethereum (ETH):** `0x31BeE169d288F624C30f863BA15D2031C3C18d57`

- **USDT (TRC20):** `TGnfALByAA61ZCyZSEWv7WFJF4rdUEWciF`

Ҳиссагузории шумо ба идома додани ин лоиҳа ва беҳтар кардани имкониятҳои он кӯмак мекунад! 🚀


## 📜 Иҷозатнома

Ин лоиҳа бо **Иҷозатномаи MIT** бароварда шудааст.

```

Иҷозатномаи MIT

Ҳуқуқи муаллиф (c) 2025 Alireza Jahani | Enalite LD

Ба ҳар кас, ки нусхаи ин нармафзор ва файлҳои ҳуҷҷатгузории вобаста ба он ("Нармафзор")-ро мегирад, ба таври ройгон иҷозат дода мешавад,
ки бидуни маҳдудият дар нармафзор кор кунад, аз ҷумла иҷозати истифода, нусхабардорӣ, тағйир додан, ҳамроҳ кардан, нашр кардан, паҳн кардан,
сублицензия додан ва/ё фурӯхтани нусхаҳои нармафзорро дода мешавад, ва ба касоне, ки нармафзор ба онҳо пешниҳод шудааст, иҷозат дода мешавад,
ки онро дар шартҳои зерин истифода баранд:

...

```



Барои матни пурраи иҷозатнома, файли [LICENSE](LICENSE)-ро бубинед.



---



## 📞 Тамос ва дастгирӣ



Барои ҳар гуна савол, пешниҳодҳо ё ҳиссагузорӣ, ба мо муроҷиат кунед:



- **Канали Telegram:** [@Enalite](https://t.me/enalite)

- **Аккаунти Telegram:** [@EnaliteLD](https://t.me/enaliteld)

- **Масъалаҳои GitHub:** [Масъала кушодан](https://github.com/umedmadamin701-arch/shazambot/issues)



Барои навсозиҳо ва мубоҳотаҳо пайваста бо мо монед!

---



🚀 **Аз истифодаи Боти Шинохти Мусиқӣ лаззат баред!** 🇹🇯
