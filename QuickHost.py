from config import Config
from ngrok import NgrokProvider

if "__main__" == __name__:
    config = Config()
    ngrok = NgrokProvider(config)
    print(ngrok.get_tunnel("http"))