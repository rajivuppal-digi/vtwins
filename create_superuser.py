import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()
from django.contrib.auth import get_user_model

User = get_user_model()
username = '1979r'
email = 'admin@example.com'
password = 'Airtel#1979'

user = User.objects.filter(username=username).first()
if not user:
    user = User.objects.create_user(username=username, email=email, password=password)
user.set_password(password)
user.is_staff = True
user.is_superuser = True
user.save()
print(f'Created or updated superuser: {username}')
