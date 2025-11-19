import logging
import os
import sys

from dotenv import load_dotenv
from flask import Flask
from flask.json import jsonify

# Load environment variables from .env file
load_dotenv()


def setup_logging(app):
    """
    Configures a simple logger that prints to the console (stdout).
    """
    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    log_format = "%(asctime)s - %(levelname)s - %(message)s"
    logging.basicConfig(
        stream=sys.stdout,
        level=log_level,
        format=log_format,
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    return logging.getLogger(__name__)


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "a_secure_default_secret_key")
app.config["DEBUG"] = os.environ.get("WS_DEBUG", "1") == "1"

# Setup logging
logger = setup_logging(app)


@app.route("/health")
def health_check():
    """Health check endpoint."""
    return jsonify(status="ok"), 200


@app.route("/")
def hello_world():
    logger.info("Hello World endpoint was called")
    return "<p>Hello, World!</p>"


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", 5001))

    logger.info("=" * 50)
    logger.info(f"Host: {host}")
    logger.info(f"Port: {port}")
    logger.info(f"Debug Mode: {app.config['DEBUG']}")
    logger.info(f"Log Level: {os.environ.get('LOG_LEVEL', 'INFO')}")
    logger.info("=" * 50)

    try:
        app.run(host=host, port=port, debug=app.config["DEBUG"])
    except Exception as e:
        logger.critical(f"Failed to start server: {str(e)}", exc_info=True)
        raise
