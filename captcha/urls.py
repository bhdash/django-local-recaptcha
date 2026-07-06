from django.urls import path
from .views import CaptchaFormView

urlpatterns = [
    path('', CaptchaFormView.as_view(), name='captcha_form'),
]
