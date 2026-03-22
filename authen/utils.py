from django.contrib.auth.tokens import PasswordResetTokenGenerator
class TokenGenerator(PasswordResetTokenGenerator):
    pass
account_activation_token = TokenGenerator()
generate_token = PasswordResetTokenGenerator()

def generate_token(user):
    return account_activation_token.make_token(user)

import six 
# ```[_{{{CITATION{{{_1{email verification - invalid token - Using Django - Django Forum](https://forum.djangoproject.com/t/email-verification-invalid-token/35883)
from django.core.mail import EmailMessage

email = EmailMessage(
    "Hello",
    "Body goes here",
    "from@example.com",
    ["to1@example.com", "to2@example.com"],
    ["bcc@example.com"],
    reply_to=["another@example.com"],
    headers={"Message-ID": "foo"},
)

