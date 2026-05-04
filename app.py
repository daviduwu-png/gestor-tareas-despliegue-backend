import os
from src import create_app

app = create_app()

if __name__ == "__main__":
    # Render: gunicorn app:app --bind 0.0.0.0:$PORT
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
