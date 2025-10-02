from pyngrok import ngrok

from config import Config


class NgrokProvider:

    def __init__(self, config: Config):
        ngrok_token = config.get_config()["ngrok_auth_token"]
        if ngrok_token == "":
            print("No ngrok auth token found. Please enter your auth token and press Enter.")
            ngrok_token = input("Ngrok Auth Token: \n").strip()
        auth_token = ngrok_token.strip()
        config.update_config("ngrok_auth_token", auth_token)
        ngrok.set_auth_token(auth_token)
        self._http_tunnel = ngrok.connect()

    def get_tunnel(self, tunnel_type: str) -> str:
        if tunnel_type == "http":
            return self._http_tunnel.public_url
        else:
            raise ValueError(f"Unsupported tunnel type: {tunnel_type}")