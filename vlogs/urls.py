from django.urls import path
from .views import HomeView, CategoryListView, PostDetailView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('category/<slug:slug>/', CategoryListView.as_view(), name='category_list'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
]
