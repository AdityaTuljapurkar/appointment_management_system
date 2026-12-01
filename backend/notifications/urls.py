from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from . import views

urlpatterns = [
path("create_request/",views.process_notification,name="create_notification")

]