from django.urls import path
from . import views


urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('post/<str:soz>', views.PostDetailView.as_view(), name='post-detail'),
    path('post-form/', views.PostFormView.as_view(), name='post-form'),
    path('post-create/', views.PostCreateView.as_view(), name='post-create'),
    path('post-delete/<int:pk>', views.PostDeleteView.as_view(), name='post-delete'),
        path('post-update/<int:pk>', views.PostUpdateView.as_view(), name='post-update'),


]