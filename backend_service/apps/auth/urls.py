from django.urls import path
from .views import SignUpView

app_name = 'Auth'

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
]