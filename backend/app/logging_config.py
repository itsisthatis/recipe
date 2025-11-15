import logging, sys
from .config import settings

def configure_logging():
    fmt = "%(asctime)s %(levelname)s [%(name)s] %(message)s"
    logging.basicConfig(stream=sys.stdout, level=getattr(logging, settings.LOG_LEVEL, "INFO"), format=fmt)