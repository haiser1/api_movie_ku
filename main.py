import os

from dotenv import load_dotenv

load_dotenv()

import sentry_sdk
from sentry_sdk.integrations.logging import LoggingIntegration

_debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
_environment = os.getenv("SENTRY_ENVIRONMENT") or (
    "development" if _debug else "production"
)
_local = _environment == "development"

sentry_sdk.init(
    dsn=os.getenv("SENTRY_DSN"),
    environment=_environment,
    release=os.getenv("SENTRY_RELEASE") or os.getenv("VERCEL_GIT_COMMIT_SHA"),
    integrations=[
        LoggingIntegration(),
    ],
    traces_sample_rate=1.0 if _local else 0.1,
    profile_session_sample_rate=1.0 if _local else 0.1,
    profile_lifecycle="trace",
)

from app import create_app

app = create_app()

if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug)
