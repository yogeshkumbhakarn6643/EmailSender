from django.urls import path
from app.views import SendMailView

urlpatterns = [
    path('', SendMailView.as_view())
]