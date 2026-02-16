from ..chat import *
from .verdicts import *

FIRST_TRY_PROMPT = "Please solve the following problem:\n\n{}\n\nOutput C++23 code **only**! Do NOT output any other content."
RETRY_PROMPT = "Your code received {}, please fix it. Output C++23 code **only**! Do NOT output any other content."
SUMMARIZE_PROMPT = "Please summarize the following problem statement, but PRESERVE the constraints on test data:\n\n{}\n\nOutput your summary **only**! Do NOT output any other content."


def extract_code(text: str) -> str:
    lines = text.splitlines()
    res = ""
    inside = False

    for line in lines:
        if len(line) >= 3 and line[:3] == "```":
            inside = not inside
            continue
        if inside:
            res += line + "\n"

    return res


class Solver:

    def __init__(self, problem: str, submit_page: str) -> None:
        self.problem = self.chat.send_and_recv(
            SUMMARIZE_PROMPT.format(problem))
        self.submit_page = submit_page
        self.chat = Chat(
            "You are a university student doing Competitive Programming. You are currently in a contest."
        )

    def submit(self, code: str):
        pass

    def solve(self):
        res = self.chat.send_and_recv(FIRST_TRY_PROMPT.format(self.problem))
        code = extract_code(res)
        verdict = self.submit(code)

        while verdict:
            res = self.chat.send_and_recv(RETRY_PROMPT.format(to_string(verdict)))
            code = extract_code(res)
            verdict = self.submit(code)
