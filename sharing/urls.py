from django.urls import path
from . import views

urlpatterns = [
    path('', views.desktop, name='desktop'),
    path('share/', views.share_item, name='share_item'),
    path('delete/<int:item_id>/', views.delete_item, name='delete_item'),
    path('get-users/', views.get_users, name='get_users'),
]