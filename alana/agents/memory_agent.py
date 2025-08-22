
import sqlite3, json, os
from datetime import datetime

DB_PATH = os.path.join(os.path.expanduser('~'), '.alana_memory.sqlite3')

class MemoryAgent:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self._init()

    def _init(self):
        c = self.conn.cursor()
        c.execute('CREATE TABLE IF NOT EXISTS prefs (tool TEXT, key TEXT, value TEXT, count INTEGER, PRIMARY KEY(tool,key))')
        c.execute('CREATE TABLE IF NOT EXISTS logs (ts TEXT, event TEXT, payload TEXT)')
        self.conn.commit()

    def log(self, event:str, payload:dict):
        c = self.conn.cursor()
        c.execute('INSERT INTO logs (ts,event,payload) VALUES (?,?,?)', (datetime.utcnow().isoformat(), event, json.dumps(payload)))
        self.conn.commit()

    def incr_pref(self, tool:str, key:str, value:str):
        c = self.conn.cursor()
        c.execute('SELECT count FROM prefs WHERE tool=? AND key=? AND value=?', (tool, key, value))
        row = c.fetchone()
        if row:
            c.execute('UPDATE prefs SET count=count+1 WHERE tool=? AND key=? AND value=?', (tool,key,value))
        else:
            c.execute('INSERT OR REPLACE INTO prefs (tool,key,value,count) VALUES (?,?,?,1)', (tool,key,value))
        self.conn.commit()

    def best_pref(self, tool:str, key:str):
        c = self.conn.cursor()
        c.execute('SELECT value FROM prefs WHERE tool=? AND key=? ORDER BY count DESC LIMIT 1', (tool,key))
        row = c.fetchone()
        return row[0] if row else None
