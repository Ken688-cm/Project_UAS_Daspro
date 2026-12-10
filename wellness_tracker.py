import json
import os
from datetime import datetime, timedelta

FILE_DATA = "data_jurnal.json"

jurnal = {}

def muat_data():
    global jurnal
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r", encoding="utf-8") as f:
            jurnal = json.load(f)

def simpan_data():
    with open(FILE_DATA, "w", encoding="utf-8") as f:
        json.dump(jurnal, f, indent=2, ensure_ascii=False)

def id_baru():
    if not jurnal:
        return "1"
    return str(max(int(k) for k in jurnal) + 1)

