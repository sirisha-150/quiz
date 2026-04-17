from django.urls import path
from .import views

urlpatterns = [
    path('members/', views.members, name='members'),
    path('send-email/', views.send_email_view, name='send-email'),
    path('register/', views.register, name='register'),
    path("login/", views.login_view, name="login"), 
    path("verify-otp/", views.verify_otp, name="verify_otp"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("edit/<int:pk>/", views.edit_product, name="edit_product"),
    path("products/", views.product_list, name="product_list"), 
    path("delete/<int:pk>/", views.delete_product, name="delete_product"),
    path("userboard/", views.userboard, name="userboard"),
    path('purchase-product/', views.purchase_product, name='purchase_product'),
    path('admin-orders/', views.admin_orders, name='admin_orders'),
    path('user-orders/', views.user_orders, name='user_orders'),
    path("resend-otp/", views.resend_otp, name="resend_otp"),
 
    #  path('', views.home, name='home'),
    #  path('sign_in/', views.signin_view, name='sign_in'),
    #  path('sign_up/', views.signup_view, name='sign_up'),
    #  path('signout/', views.signout_view, name='signout'),
]
