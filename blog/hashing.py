import bcrypt


class Hash():
    @staticmethod
    def bcrypt(password : str):
        # bcrypt only uses the first 72 bytes, and newer versions reject anything longer
        password_bytes = password.encode('utf-8')[:72]
        return bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode('utf-8')
