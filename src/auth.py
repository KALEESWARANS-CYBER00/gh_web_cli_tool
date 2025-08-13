import keyring

SERVICE_NAME = "gh_web_cli_tool"

def save_token(token: str):
    keyring.set_password(SERVICE_NAME, "github_token", token)

def load_token() -> str | None:
    return keyring.get_password(SERVICE_NAME, "github_token")
