# import random
# from django.utils import timezone
# from datetime import timedelta
# from django.core.mail import send_mail
# from django.conf import settings

# def generate_otp(length=6):
#     return ''.join(random.choices('0123456789', k=length))

# def send_otp_email(member, code):
#     subject = "Your OTP Code"
#     message = (
#         f"Hello {member.firstname},\n\n"
#         f"Your OTP code is: {code}\n"
#         f"This code will expire in 5 minutes.\n\n"
#         "If you did not request this, please ignore."
#     )
#     send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [member.email])



import random
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from django.conf import settings

def generate_otp(length=6):
    return ''.join(random.choices('0123456789', k=length))

def send_otp_email(member, code):
    subject = "Your OTP Code"

    message = f"Hello {member.firstname}, your OTP is {code}"
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [member.email]

    send_mail(subject, message, from_email, recipient_list)
    message = f"Hello {member.firstname}, your OTP is {code}"
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [member.email]

    send_mail(subject, message, from_email, recipient_list)
