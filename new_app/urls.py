from tkinter.font import names

from django.urls import path

from new_app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('snippet_list', views.snippet_list, name='snippet_list'),
    path('snippet_detail/<int:id>', views.snippet_detail, name= 'snippet_detail'),
    path("snippets/", views.SnippetList.as_view()),
    path("snippets/<int:pk>/", views.SnippetDetail.as_view()),
    path('SnippetList', views.SnippetList.as_view()),
    path('SnippetDetail/<int:pk>', views.SnippetDetail.as_view())
]