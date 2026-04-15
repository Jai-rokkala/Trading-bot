from bot.logging_config import setup_logging
from bot.cli import run


def main():
    """
    Entry point for the trading bot application.
    Initializes logging and starts CLI.
    """
    setup_logging()
    run()


if __name__ == "__main__":
    main()