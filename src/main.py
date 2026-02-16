import os

from . import chat, config


def ask_for_config() -> None:
    for key in config.ENV_LIST:
        if not os.getenv(key):
            # `key` is missing
            val = input(f"{key} = ")
            os.putenv(key, val)

    config.reload()


def main() -> None:
    # Initialize
    print(config.TITLE_SCREEN)
    ask_for_config()
    chat.test_config()

    # Ask for info



if __name__ == "__main__":
    main()
