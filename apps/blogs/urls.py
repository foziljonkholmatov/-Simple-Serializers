from django.urls import path
from . import views

app_name = 'post'

urlpatterns = [
    path("posts/", views.post_list_create, name="post-list-create"),
    path("posts/<int:pk>/", views.post_detail, name="post-detail"),
]
