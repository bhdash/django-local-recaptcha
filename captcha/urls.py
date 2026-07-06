from django.urls import path
from .views import CaptchaFormView, captcha_refresh

urlpatterns = [
    path('', CaptchaFormView.as_view(), name='captcha_form'),
    path('refresh/', captcha_refresh, name='captcha_refresh'),
]
