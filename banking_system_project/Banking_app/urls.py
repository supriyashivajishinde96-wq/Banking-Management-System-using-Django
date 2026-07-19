from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from .views import ChatbotAPIView
from django.contrib.auth.views import LoginView, LogoutView
from . import views

app_name = 'banking'

urlpatterns = [
    path('', views.RoleBasedLoginView.as_view(), name='login'),
path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view,name='logout'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('chatbot/', views.ChatbotAPIView.as_view(), name='chatbot-api'),
    path('register/', views.RegisterView.as_view(), name='register'),
    # path('activate/<uidb64>/<token>/', views.ActivateAccountView.as_view(), name='activate'),
    path(
    'password-change/',
    auth_views.PasswordChangeView.as_view(
        template_name='registration/password_change_form.html'
    ),
    name='password_change'
    ),

    path(
    'password-change/done/',
    auth_views.PasswordChangeDoneView.as_view(
        template_name='registration/password_change_done.html'
    ),
    name='password_change_done'
    ),
    path(
    'forgot-password/',
    views.forgot_password,
    name='forgot_password'
    ),
    path('customers/', views.CustomerListView.as_view(), name='customer-list'),
    path('customers/add/', views.CustomerCreateView.as_view(), name='customer-add'),
    path('customers/<int:pk>/profile/', views.CustomerProfileView.as_view(),name = 'customer-profile'),
    path('customers/<int:pk>/edit/', views.CustomerUpdateView.as_view(), name='customer-edit'),
    path('customers/<int:pk>/delete/', views.CustomerDeleteView.as_view(), name='customer-delete'),
    path('accounts/', views.AccountListView.as_view(), name='account-list'),
    path('accounts/add/', views.AccountCreateView.as_view(), name='account-add'),
    path('accounts/<int:pk>/edit/', views.AccountUpdateView.as_view(), name='account-edit'),
    path('accounts/<int:pk>/delete/', views.AccountDeleteView.as_view(), name='account-delete'),
    path(
    "accounts/<int:pk>/",
    views.AccountDetailView.as_view(),
    name="account-detail"),
    path(
    "deposit/",
    views.DepositView.as_view(),
    name="deposit",
),

    path(
    "withdraw/",
    views.WithdrawView.as_view(),
    name="withdraw",
),
    path(
    "transfer/",
    views.TransferView.as_view(),
    name="transfer"
),
    path(
    "accounts/<int:pk>/statement/",
    views.AccountStatementView.as_view(),
    name="account-statement",
),
    path('transactions/', views.TransactionListView.as_view(), name='transaction-list'),
    path('transactions/add/', views.TransactionCreateView.as_view(), name='transaction-add'),
    path('transactions/<int:pk>/delete/', views.TransactionDeleteView.as_view(), name='transaction-delete'),

    path(
    "loans/",
    views.LoanListView.as_view(),
    name="loan-list"
),

path(
    "loans/add/",
    views.LoanCreateView.as_view(),
    name="loan-add"
),

path(
    "loans/<int:pk>/edit/",
    views.LoanUpdateView.as_view(),
    name="loan-edit"
),

path(
    "loans/<int:pk>/delete/",
    views.LoanDeleteView.as_view(),
    name="loan-delete"
),

path(
    "loans/<int:pk>/",
    views.LoanDetailView.as_view(),
    name="loan-detail",
),
]
