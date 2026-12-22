import os
from dotenv import load_dotenv

# Reads the .env file end exports the enviroment parameters to terminal
load_dotenv()

def _get_required_env(name: str):
    env_value = os.getenv(name)

    if not env_value:
        raise ValueError(f"Enviromental variable {name} is missing!"
                        "Please copy .env.example to .env and fill it in.")
    
    return env_value

# ------------------------------------------------------------------------------------------------
SAUCE_USERNAME = _get_required_env("SAUCE_USERNAME")
SAUCE_PASSWORD = _get_required_env("SAUCE_PASSWORD")
