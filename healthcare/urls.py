from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('plans/', views.plans, name='plans'),
    path('search/', views.search, name='search'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('submit-claim/', views.submit_claim, name='submit_claim'),
    path('my-claims/', views.my_claims, name='my_claims'),
    path('manage-claims/', views.manage_claims, name='manage_claims'),
    path('update-claim/<int:claim_id>/<str:status>/', views.update_claim_status, name='update_claim'),

]

