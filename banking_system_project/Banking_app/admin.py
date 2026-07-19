from django.contrib import admin
from .models import Loan
from .models import (
    UserProfile,
    Customer,
    Account,
    Transaction,
    Loan
)


# -------------------------
# User Profile
# -------------------------
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'role',
        'phone',
        'email_verified',
    )

    list_filter = (
        'role',
        'email_verified',
    )

    search_fields = (
        'user__username',
        'user__email',
        'phone',
    )


# -------------------------
# Customer
# -------------------------
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'first_name',
        'last_name',
        'email',
        'phone',
        'gender',
        'kyc_verified',
        'created_at',
    )

    list_filter = (
        'gender',
        'kyc_verified',
        'created_at',
    )

    search_fields = (
        'first_name',
        'last_name',
        'email',
        'phone',
        'aadhaar_number',
        'pan_number',
    )

    ordering = (
        '-created_at',
    )


# -------------------------
# Account
# -------------------------
@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):

    list_display = (
        'account_number',
        'customer',
        'account_type',
        'balance',
        'is_active',
        'created_at',
    )

    list_filter = (
        'account_type',
        'is_active',
    )

    search_fields = (
        'account_number',
        'customer__first_name',
        'customer__last_name',
    )

    ordering = (
        '-created_at',
    )


# -------------------------
# Transaction
# -------------------------
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):

    list_display = (
        'account',
        'transaction_type',
        'amount',
        'transaction_date',
    )

    list_filter = (
        'transaction_type',
        'transaction_date',
    )

    search_fields = (
        'account__account_number',
    )

    ordering = (
        '-transaction_date',
    )


# -------------------------
# Loan
# -------------------------

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'amount',
        'loan_type',
        'interest_rate',
        'status',
        'created_at',
    )

    search_fields = (
        'customer__first_name',
        'customer__last_name',
        'loan_type',
        'status',
    )

    list_filter = (
        'loan_type',
        'status',
    )

    ordering = ('-created_at',)