import os

from openai import (APIConnectionError, APIError, AuthenticationError,
                    BadRequestError, ConflictError, InternalServerError,
                    NotFoundError, OpenAI, PermissionDeniedError,
                    RateLimitError, UnprocessableEntityError)
from retry import retry

from . import config


class Chat:

    def __init__(self, system_prompt: str) -> None:
        self.client = OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)
        self.messages = [{"role": "system", "content": system_prompt}]

    @retry(tries=3, delay=2500)
    def send_and_recv(self, msg: str):
        # Update context
        self.messages.append({"role": "user", "content": msg})

        # Send messages
        try:
            response = self.client.chat.completions.create(
                model=config.MODEL_NAME,  # type: ignore
                messages=self.messages,  # type: ignore
                stream=False)
            self.messages.append(response.choices[0].message)
            return response.choices[0].message.content
        except AuthenticationError:
            print("Error: Invalid or expired API key.")
            raise
        except PermissionDeniedError:
            print("Error: Not enough permission.")
            raise
        except NotFoundError:
            print("Error: 404 not found.")
            raise
        except BadRequestError:
            print("Error: Missing field.")
            raise
        except ConflictError:
            print("Error: Conflicts with current state.")
            raise
        except UnprocessableEntityError:
            print("Error: The server refused to process requests. Go to a wall and think about what you did.")
            raise
        except InternalServerError:
            print("Error: Successful hack attempt.")
            raise
        except Exception as e:
            print("Error: {e}")
            raise


def test_config() -> None:
    chat = Chat("You are an assistant. Reply in short and concise sentences.")
    chat.send_and_recv("Hi.")
