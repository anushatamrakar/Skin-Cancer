from django.urls import path
from .views import (
    UserPredictionHistoryView,
)

urlpatterns = [
    path('history/', UserPredictionHistoryView.as_view(), name='user-history'),

]
