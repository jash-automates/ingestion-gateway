import hashlib
import hmac

from verify import verify_signature


def test_valid_signature():
    good = hmac.new(b"abc", b"1700000000.hello", hashlib.sha256).hexdigest()
    assert verify_signature("abc", "1700000000", b"hello", good) == True


def test_wrong_signature():
    assert verify_signature("abc", "1700000000", b"hello", "fakefake") == False


def test_missing_signature():
    assert verify_signature("abc", "1700000000", b"hello", None) == False


def test_tampered_body():
    good = hmac.new(b"abc", b"1700000000.hello", hashlib.sha256).hexdigest()
    assert verify_signature("abc", "1700000000", b"heLLo", good) == False
