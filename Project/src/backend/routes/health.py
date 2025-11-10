from . import api

@api.get("/health")
def health():
    # No database or app logic here—just a build-time ping.
    return {"status": "ok"}