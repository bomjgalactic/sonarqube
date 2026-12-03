import os
import subprocess


def verify_token(user_token: str) -> bool:
    expected_token = os.getenv("APP_ADMIN_TOKEN", "")
    if not expected_token:
        return False
    return user_token == expected_token


def ping_host(host: str) -> str:
    result = subprocess.check_output(["ping", "-c", "1", host], shell=False, text=True)
    return result
