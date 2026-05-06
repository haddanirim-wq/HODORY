import os

import uvicorn
from dotenv import load_dotenv

from directeur.app import create_app

load_dotenv()

app = create_app()


if __name__ == "__main__":
    reload_enabled = os.getenv("HODORY_RELOAD", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }
    host = os.getenv("HODORY_HOST", "0.0.0.0").strip() or "0.0.0.0"
    # Render exposes the HTTP port through PORT; locally we keep the project default.
    port = int(os.getenv("PORT") or os.getenv("HODORY_DIRECTEUR_PORT", "8000"))
    uvicorn.run(
        "main_hodory:app",
        host=host,
        port=port,
        reload=reload_enabled,
    )
