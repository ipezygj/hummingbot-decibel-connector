""" Technical implementation for Hummingbot Gateway V2.1 - Decibel Auth. """
import hmac, hashlib, time

class DecibelPerpetualAuth:
    def __init__(self, api_key: str, secret_key: str):
        self.api_key = api_key
        self.secret_key = secret_key

    def generate_auth_dict(self, method: str, endpoint: str, params: dict = None):
        timestamp = str(int(time.time() * 1000))
        payload = f"{timestamp}{method.upper()}{endpoint}"
        signature = hmac.new(self.secret_key.encode(), payload.encode(), hashlib.sha256).hexdigest()
        return {"X-DBL-APIKEY": self.api_key, "X-DBL-SIGNATURE": signature, "X-DBL-TIMESTAMP": timestamp}
