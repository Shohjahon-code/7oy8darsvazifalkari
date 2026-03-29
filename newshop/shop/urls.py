from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('category/<slug:category_slug>/', views.product_by_category, name='by_category'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
]
