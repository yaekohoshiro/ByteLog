from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Аутентификация
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.RegisterView.as_view(), name='register'),
    
    # Профиль
    path('profile/update/', views.profile_update, name='profile-update'),
    path('profile/<str:username>/', views.ProfileView.as_view(), name='profile'),

    # Блог
    path('', views.PostListView.as_view(), name='post-list'),
    path('category/<slug:category_slug>/', views.PostListView.as_view(), name='category-posts'),
    path('post/new/', views.PostCreateView.as_view(), name='post-create'),
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post-detail'),
    path('post/<slug:slug>/update/', views.PostUpdateView.as_view(), name='post-update'),
    path('post/<slug:slug>/delete/', views.PostDeleteView.as_view(), name='post-delete'),
    path('post/<slug:slug>/comment/', views.add_comment, name='add-comment'),
]