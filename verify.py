import hmac
import hashlib

def verify_signature(secret,raw_body,signature_header):
    if signature_header is None :
        return False
    expected = hmac.new(key=secret.encode("utf-8"), msg=raw_body,digestmod=hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected,signature_header)    