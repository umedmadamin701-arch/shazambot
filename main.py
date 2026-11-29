import asyncio
import argparse
from aiohttp import web
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application

from app.handlers import register_bot_routes
from app.core.bot import bot
from app.core.dispatcher import dp
from app.config import config
from app.models import Base
from app.database import engine
from app.logger import *


async def start_polling(info):
    dp["bot_info"] = info
    await register_bot_routes(dp)
    print("✅ Бот дар реҷаи polling кор мекунад...")
    await dp.start_polling(bot)


async def start_webhook(info, port):
    # Санҷиши дуруст будани WEBHOOK_PATH ва WEBHOOK_URL
    # (ҳалли хатои "path should be started with / or be empty")
    webhook_path = config.WEBHOOK_PATH
    if not webhook_path or not webhook_path.startswith("/"):
        webhook_path = "/webhook"
        print(f"⚠️  WEBHOOK_PATH холӣ ё нодуруст буд. Ба таври худкор '/webhook' гузошта шуд.")
        config.WEBHOOK_PATH = webhook_path

    webhook_url = config.WEBHOOK_URL
    if not webhook_url:
        print("❌ ХАТО: WEBHOOK_URL холӣ аст!")
        print("   Дар Render → Environment илова кунед:")
        print("   WEBHOOK_URL = https://your-app-name.onrender.com")
        print("   (бе /webhook дар охириш)")
        return

    print(f"ℹ️  WEBHOOK_URL  = {webhook_url}")
    print(f"ℹ️  WEBHOOK_PATH = {webhook_path}")

    async def on_startup(app):
        await bot.set_webhook(
            f"{webhook_url}{webhook_path}",
            secret_token=config.SECRET
        )
        print(f"✅ Webhook танзим шуд: {webhook_url}{webhook_path}")

    async def on_shutdown(app):
        await bot.delete_webhook()
    
    dp["bot_info"] = info
    await register_bot_routes(dp)
    
    app = web.Application()
    app.on_startup.append(on_startup)
    app.on_shutdown.append(on_shutdown)
    
    # Endpoint-и health check барои Render (ҷавоби "OK" медиҳад)
    async def health_check(request):
        return web.Response(text="OK", status=200)
    
    # Endpoint-и debug барои санҷиши webhook
    async def debug_info(request):
        try:
            webhook_info = await bot.get_webhook_info()
            debug_data = {
                "bot_username": info.username if hasattr(info, 'username') else "unknown",
                "webhook_url_config": webhook_url,
                "webhook_path_config": webhook_path,
                "full_webhook_url": f"{webhook_url}{webhook_path}",
                "secret_set": bool(config.SECRET),
                "telegram_webhook_info": {
                    "url": webhook_info.url,
                    "has_custom_certificate": webhook_info.has_custom_certificate,
                    "pending_update_count": webhook_info.pending_update_count,
                    "last_error_date": str(webhook_info.last_error_date) if webhook_info.last_error_date else None,
                    "last_error_message": webhook_info.last_error_message,
                    "max_connections": webhook_info.max_connections,
                },
                "advice": ""
            }
            # Тавсияҳои автоматӣ
            if not webhook_info.url:
                debug_data["advice"] = "❌ Webhook ба Telegram танзим нашудааст! Санҷед: WEBHOOK_URL дуруст аст?"
            elif webhook_info.url != f"{webhook_url}{webhook_path}":
                debug_data["advice"] = f"❌ Webhook URL нодуруст: Telegram {webhook_info.url}-ро истифода мебарад, аммо бояд {webhook_url}{webhook_path} бошад"
            elif webhook_info.pending_update_count > 0:
                debug_data["advice"] = f"⚠️ {webhook_info.pending_update_count} update-и интизорӣ. Ехтимолан webhook ҷавоб намедиҳад."
            elif webhook_info.last_error_message:
                debug_data["advice"] = f"❌ Хатои охирин: {webhook_info.last_error_message}"
            else:
                debug_data["advice"] = "✅ Ҳама чиз дуруст аст! Бот бояд кор кунад."
            return web.json_response(debug_data, status=200)
        except Exception as e:
            return web.json_response({"error": str(e), "type": type(e).__name__}, status=500)
    
    # Endpoint-и reset барои аз нав танзим кардани webhook
    # (ҳангоми хатои 404 ё дигар хатоҳо, инро дар браузер кушоед)
    async def reset_webhook(request):
        try:
            # 1. Аввал webhook-ро тоза кунед
            await bot.delete_webhook()
            print("Webhook тоза шуд")
            
            # 2. Webhook-ро аз нав танзим кунед
            await bot.set_webhook(
                f"{webhook_url}{webhook_path}",
                secret_token=config.SECRET,
                drop_pending_updates=True  # паёмҳои интизориро тоза мекунад
            )
            print(f"Webhook аз нав танзим шуд: {webhook_url}{webhook_path}")
            
            # 3. Ҳолати навро санҷед
            new_info = await bot.get_webhook_info()
            return web.json_response({
                "status": "success",
                "message": "Webhook аз нав танзим шуд! Паёмҳои интизорӣ тоза шуданд.",
                "new_webhook_url": new_info.url,
                "new_pending_count": new_info.pending_update_count,
                "last_error": new_info.last_error_message,
                "next_step": "Ҳозир дар Telegram /start-ро ба бот фиристед!"
            }, status=200)
        except Exception as e:
            return web.json_response({
                "status": "error",
                "error": str(e),
                "type": type(e).__name__
            }, status=500)
    
    app.router.add_get("/", health_check)
    app.router.add_get("/health", health_check)
    app.router.add_get("/debug", debug_info)
    app.router.add_get("/reset", reset_webhook)
    
    SimpleRequestHandler(dispatcher=dp, bot=bot, secret_token=config.SECRET).register(app, path=webhook_path)
    setup_application(app, dp, bot=bot)

    print("✅ Бот дар реҷаи webhook кор мекунад...")

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, host="0.0.0.0", port=port)
    await site.start()

    await asyncio.Event().wait()


async def main(mode: str, port: int = 8000):
    print("Санҷиши базаи додаҳо...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    bot_info = await bot.get_me()
    
    if mode == "polling":
        await start_polling(bot_info)
    elif mode == "webhook":
        await start_webhook(bot_info, port)
    else:
        print("❌ Реҷаи нодуруст! Аз 'polling' ё 'webhook' истифода кунед.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ботро дар реҷаи polling ё webhook оғоз кунед.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-p", "--polling", action="store_true", help="Ботро дар реҷаи polling оғоз кунед")
    group.add_argument("-w", "--webhook", action="store_true", help="Ботро дар реҷаи webhook оғоз кунед")
    parser.add_argument("--port", type=int, default=8000, help="Рақами порт барои реҷаи webhook (пешфарз: 8000)")

    args = parser.parse_args()
    mode = "polling" if args.polling else "webhook"
    asyncio.run(main(mode, args.port))
