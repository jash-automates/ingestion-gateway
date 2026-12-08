import hashlib
import hmac


def verify_signature(secret, timestamp, raw_body, signature_header):
    if signature_header is None:
        return False
    signed_text = timestamp.encode("utf-8") + b"." + raw_body
    expected = hmac.new(
        key=secret.encode("utf-8"), msg=signed_text, digestmod=hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature_header)
