from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('form/', views.cv_form, name='cv_form'),
    path('analyze-keywords/', views.analyze_keywords, name='analyze_keywords'),
]