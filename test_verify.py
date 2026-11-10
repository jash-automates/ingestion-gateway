from verify import verify_signature
import hmac
import hashlib

def test_valid_signature():
    good = hmac.new(b"abc", b"hello", hashlib.sha256).hexdigest()
    assert verify_signature("abc", b"hello" ,good) == True

def test_wrong_signature():
    assert verify_signature("abc", b"hello","fakefake") == False

def test_missing_signature():
    assert verify_signature("abc", b"hello", None) == False

def test_tampered_body():
     good = hmac.new(b"abc", b"hello", hashlib.sha256).hexdigest()
     assert verify_signature("abc", b"heLLo" ,good) == False



