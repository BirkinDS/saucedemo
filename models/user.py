from dataclasses import dataclass

@dataclass(frozen=True)
class User:
    username: str
    password: str

STANDARD_USER = User("standard_user", "secret_sauce")
LOCKED_OUT_USER = User("locked_out_user", "secret_sauce")
PROBLEM_USER = User("problem_user", "secret_sauce")
