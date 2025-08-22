
from ..trusted import TRUSTED_DOMAINS
import re

class WebAgent:
    def __init__(self):
        self.sources_used = []

    def quick_awareness(self):
        # Stub: pretend we cached headlines
        return {'cache': True, 'sources': list(TRUSTED_DOMAINS.keys())[:5]}

    def is_trusted(self, url:str)->bool:
        for key, domains in TRUSTED_DOMAINS.items():
            for d in domains:
                if d in url:
                    self.sources_used.append(key)
                    return True
        return False

    def search(self, query:str):
        # Stub that returns no network call, just marks source as chatgpt local
        self.sources_used.append('chatgpt')
        return [{'title':'Stub result', 'url':'local://cache', 'snippet':'This is a local stub.'}]
