import logging
import json
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("operations.log", encoding="utf-8"),
    ],
)

logger = logging.getLogger("loyalty_app")


def log_operation(action: str, user_email: str, details: str = ""):
    entry = {
        "action": action,
        "user": user_email,
        "date": datetime.utcnow().isoformat(),
        "details": details,
    }
    logger.info(json.dumps(entry, ensure_ascii=False))
