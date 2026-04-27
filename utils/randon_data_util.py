import random
import string


class RandomData:

    @staticmethod
    def random_email():
        text = ''.join(random.choices(string.ascii_lowercase, k=6))
        return f"{text}@gmail.com"

    @staticmethod
    def random_text(length=8):
        return ''.join(random.choices(string.ascii_letters, k=length))