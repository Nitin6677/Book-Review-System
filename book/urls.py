from django.urls import path
from book.views import book_create_view, book_list_view, book_detail_view, book_update_view,book_delete_view

urlpatterns = [
    path('book_create/', book_create_view, name='book_create'),
    path('book_list/', book_list_view, name='book_list'),
    path('book_detail/<int:pk>/',book_detail_view, name='book_detail'),
    path('book/<int:pk>/update/', book_update_view, name='book_update'),
    path('book/<int:pk>/delete/',book_delete_view,name='book_delete')
]
