from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('homework/', views.homework, name='homework'),
    path('documents/', views.documents, name='documents'),
    path('documents/file/<str:filename>', views.document_file, name='document_file'),
    path('module/<int:module_number>/', views.quiz, name='quiz'),
    path('module/<int:module_number>/notes/', views.notes_api, name='notes_api'),
    path('module/<int:module_number>/notes/<int:note_id>/', views.note_detail_api, name='note_detail_api'),
]
