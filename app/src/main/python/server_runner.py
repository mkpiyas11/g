import asyncio
import os
import sys
import threading
import traceback

_started = False
_lock = threading.Lock()
_last_error = ""

def get_last_error():
    return _last_error

def _run(data_dir):
    global _last_error
    try:
        if not sys.argv:
            sys.argv = ["app.py"]
        os.environ["PORT"] = "20002"
        os.environ["HOME"] = data_dir
        os.makedirs(os.path.join(data_dir, "teams"), exist_ok=True)
        import app as piy_app
        piy_app.WEB_HOST = "127.0.0.1"
        piy_app.WEB_PORT = 20002
        piy_app.TEAMS_DIR = os.path.join(data_dir, "teams")
        piy_app.ACCOUNTS_FILE = os.path.join(data_dir, "accounts.json")
        piy_app.TOKEN_CACHE_FILE = os.path.join(data_dir, "token_cache.json")
        piy_app.DEVICES_FILE = os.path.join(data_dir, "devices.json")
        piy_app.GLORY_FILE = os.path.join(data_dir, "glory.json")
        piy_app.CLAN_HISTORY_FILE = os.path.join(data_dir, "clan_history.json")
        piy_app.USERS_FILE = os.path.join(data_dir, "users.json")
        piy_app.COUPONS_FILE = os.path.join(data_dir, "coupons.json")
        piy_app.NOTICES_FILE = os.path.join(data_dir, "notices.json")
        asyncio.run(piy_app.main())
    except BaseException:
        _last_error = traceback.format_exc()
        traceback.print_exc()

def start_in_thread(data_dir):
    global _started
    with _lock:
        if _started:
            return
        _started = True
        t = threading.Thread(target=_run, args=(data_dir,), daemon=True)
        t.start()
