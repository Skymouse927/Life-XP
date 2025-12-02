from flask import Blueprint
api = Blueprint("api", __name__, url_prefix="/api")

# register endpoint stubs (only health now)
from . import health  # noqa: F401