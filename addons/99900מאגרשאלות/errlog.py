"""Minimal error log for this add-on: user_files/errors.log (kept across add-on updates).
Users can send this file to support instead of describing the problem."""
import datetime
import os
import traceback

_LOG = os.path.join(os.path.dirname(__file__), "user_files", "errors.log")
_MAX_BYTES = 200_000


def log_error(context: str) -> None:
    """Record the exception currently being handled. Never raises."""
    traceback.print_exc()
    try:
        os.makedirs(os.path.dirname(_LOG), exist_ok=True)
        if os.path.exists(_LOG) and os.path.getsize(_LOG) > _MAX_BYTES:
            os.replace(_LOG, _LOG + ".old")
        with open(_LOG, "a", encoding="utf-8") as f:
            f.write(f"--- {datetime.datetime.now():%Y-%m-%d %H:%M:%S} {context}\n{traceback.format_exc()}\n")
    except Exception:
        pass
