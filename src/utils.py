import time
import requests
from typing import Optional
from .config import DEFAULT_HEADERS, REQUEST_DELAY_SECONDS

class PoliteSession(requests.Session):
    def __init__(self, delay: float = REQUEST_DELAY_SECONDS, headers: Optional[dict]=None):
        super().__init__()
        self.delay = delay
        self.headers.update(headers or DEFAULT_HEADERS)
        self._last_req_ts = 0.0

    def get(self, url, *args, **kwargs):
        self._throttle()
        return super().get(url, *args, **kwargs)

    def _throttle(self):
        elapsed = time.time() - self._last_req_ts
        if elapsed < self.delay:
            time.sleep(self.delay - elapsed)
        self._last_req_ts = time.time()
