from django.urls import path
from .views import (
    note_create,
    note_detail,
    note_list,
    note_update,
    note_delete
)

"""
URL patterns for the Sticky Notes application.

Maps incoming URLs to the appropriate view functions.
"""

urlpatterns = [
    path('', note_list, name='note_list'),
    path('create/', note_create, name='note_create'),
    path('update/<int:pk>/', note_update, name='note_update'),
    path('delete/<int:pk>/', note_delete, name='note_delete'),
    path('detail/<int:pk>/', note_detail, name='note_detail'),
]
