import json
import os

from aqt import mw

_repo_struct_cache = None


def load_repo_struct():
    """Return the parsed repo_struct.json, reading the file only once per session.
    Callers must treat the result as read-only."""
    global _repo_struct_cache
    if _repo_struct_cache is None:
        with open(os.path.join(os.path.dirname(__file__), "repo_struct.json"), "r", encoding='ISO-8859-8') as f:
            _repo_struct_cache = json.load(f)
    return _repo_struct_cache


def gc(arg, fail=False):
    conf = mw.addonManager.getConfig(__name__)
    try:
        return conf[arg]
    except (KeyError, TypeError):  # missing key, or no config at all
        return fail


def wc(key, val, second_key=None):
    conf = mw.addonManager.getConfig(__name__)
    if conf:
        if second_key is not None:
            # The shipped config.json stores some of these keys as plain strings
            # (e.g. "last_day_imported": "2023-00-00"); indexing them would crash.
            if not isinstance(conf.get(key), dict):
                conf[key] = {}
            conf[key][second_key] = val
        else:
            conf[key] = val
        mw.addonManager.writeConfig(__name__, conf)
    else:
        mw.addonManager.writeConfig(__name__, {key: val})
