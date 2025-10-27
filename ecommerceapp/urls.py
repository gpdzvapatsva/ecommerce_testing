from django.urls import path
from . import views
urlpatterns = [
    path("", views.index, name='index'),
    path("products/", views.product_list, name='product_list'),
    path("add/", views.add, name='add_product'),
    path('delete/<int:id>/', views.delete, name='delete_product'),
]
