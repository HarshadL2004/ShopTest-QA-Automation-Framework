import logging
import time
from urllib.parse import urljoin

import requests

from config.settings import settings

logger = logging.getLogger(__name__)


class BaseApiClient:
    def __init__(self, base_url, timeout=None, session=None):
        self.base_url = f"{base_url.rstrip('/')}/"
        self.timeout = settings.api_timeout if timeout is None else timeout
        if self.timeout <= 0:
            raise ValueError("Request timeout must be greater than zero.")
        self.session = session or requests.Session()

    def get(self, path, params=None):
        url = urljoin(self.base_url, path.lstrip("/"))
        started = time.monotonic()
        logger.info("GET %s", url)
        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
        except requests.RequestException:
            logger.exception("GET request failed for %s", url)
            raise

        elapsed = time.monotonic() - started
        logger.info("GET %s returned %s in %.3fs", url, response.status_code, elapsed)
        return response

    def close(self):
        self.session.close()
