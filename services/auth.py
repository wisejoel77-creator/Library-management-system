import hashlib

class AuthService:

    @staticmethod
    def hash_password(password):

        return hashlib.sha256(
            password.encode()
        ).hexdigest()

    @staticmethod
    def verify(password, hashed):

        return (
            hashlib.sha256(
                password.encode()
            ).hexdigest()
            == hashed
        )