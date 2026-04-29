"""Entry point for the project."""

from ai_project.train import train
from ai_project.utils import setup_logging


def main() -> None:
    setup_logging()
    train()


if __name__ == "__main__":
    main()
