"""Main server entrypoint for USevgi Platform."""

import uvicorn
from usevgi.config import get_settings
from usevgi.app import create_app


def main():
    settings = get_settings()
    app = create_app(settings=settings)
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    main()
