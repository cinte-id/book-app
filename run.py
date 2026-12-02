import os

from app import create_app
from app.seed import seed

app = create_app(os.getenv("DATABASE_URL", "sqlite:///ledger.db"))

if __name__ == "__main__":
    with app.config["Session"]() as session:
        seed(session)
    app.run(host="0.0.0.0", port=5001, debug=True)
