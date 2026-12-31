from django.urls import path

from . import views

app_name = 'encyclopedia'
urlpatterns = [
    path("", views.index, name="index"),
    path("entry/<str:title>", views.entry, name="entry"),
    path("search", views.search, name="search"),
    path("new-entry", views.new_entry, name="new-entry"),
    path("edit-entry/<str:title>", views.edit_entry, name="edit-entry")
]
