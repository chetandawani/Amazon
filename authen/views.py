from django.shortcuts import render, redirect,HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_decode,urlsafe_base64_encode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from .utils import TokenGenerator, generate_token
from django.utils.encoding import force_str,force_bytes
from django.core.mail import EmailMessage,send_mail
from django.conf import settings
from django.views.generic import View
from .utils import generate_token
from Ecommerce.settings import EMAIL_HOST_USER
import smtplib
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth import authenticate,login,logout


class TokenGenerator(PasswordResetTokenGenerator):
    pass
account_activation_token = TokenGenerator()
def generate_token(user):
    return account_activation_token.make_token(user)

def signup(request):
    if request.method == "POST":
        Email = request.POST['email']
        pswd = request.POST['pswd1']
        cp = request.POST['pswd2']

        if pswd != cp:
            messages.warning(request, "Your Password & Confirm_Password isn't Matching")
            return render(request, "signUp.html")

        try:
            if User.objects.get(username=Email):
                messages.info(request, "UserName is Already Exist & Taken! Please Use another Unregister Email")
                return render(request, "signUp.html")
        except User.DoesNotExist:
            pass

        user = User.objects.create_user(Email, Email, pswd)
        user.is_active = False
        user.save()

        email_subject = 'Activate Your Account'
        message = render_to_string('activate.html', {
            'user': user,
            'domain': '127.0.0.1:8000',
            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
            'token': PasswordResetTokenGenerator().make_token(user),
        })
        email_message = EmailMessage(email_subject, message, settings.EMAIL_HOST_USER, [user.email])
        try:
            email_message.send()
        except smtplib.SMTPServerDisconnected:
            messages.error(request, "SMTP server connection was lost. Please try again later.")
            return render(request, "signUp.html")

        messages.success(request, "Activate your account by clicking the link in your Gmail")
        return render(request, 'login.html')

    return render(request, "signUp.html")

class ActivateAccountView(View):
    def get(self, request, uidb64, token):
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            user = None

        if user is not None and PasswordResetTokenGenerator().check_token(user, token):
            user.is_active = True
            user.save()
            messages.info(request, "Your Account has been Activated Successfully")
            return redirect('li')  # Redirect to login page

        return render(request, 'activatefail.html')

    
def loginhandle(request):
    if request.method == "POST":
        Email = request.POST['email']
        pswd = request.POST['pswd1']
        myuser = authenticate(username=Email, password=pswd)
        

        if myuser is not None:
            login(request, myuser)
            messages.success(request, "Congratulations, your login has been successful")
            return redirect('/')
        else:
            messages.warning(request, "Invalid Credentials")
            return render(request, "login.html")

    return render(request, "login.html")


def handlelogout(request):
    logout(request)
    messages.info(request, "Logout Successfully")
    return redirect('/auth/logIn')
