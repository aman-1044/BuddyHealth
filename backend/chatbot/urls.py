# urls.py in your app

from django.urls import path
from .views import RegisterView, TokenObtainPairView, AnalyzeView
from .views import ChatHistoryListCreateView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('analyze/', AnalyzeView.as_view(), name='analyze'),
    path('history/', ChatHistoryListCreateView.as_view(), name='chat-history'),
]