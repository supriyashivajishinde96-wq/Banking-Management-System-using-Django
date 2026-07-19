from django import forms
from .models import Account
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


from .models import Customer, Account, Transaction, Loan


# -----------------------------
# User Registration Form
# -----------------------------
class UserRegistrationForm(UserCreationForm):

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control'
        })
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-control'
        })

        self.fields['password1'].widget.attrs.update({
            'class': 'form-control'
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-control'
        })


# -----------------------------
# Customer Form
# -----------------------------
class CustomerForm(forms.ModelForm):

    class Meta:

        model = Customer

        fields = "__all__"

        widgets = {

            'first_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'gender': forms.Select(attrs={
                'class': 'form-select'
            }),

            'dob': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),

            'aadhaar_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'pan_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'photo': forms.FileInput(attrs={
                'class': 'form-control'
            }),

            'kyc_verified': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


# -----------------------------
# Account Form
# -----------------------------
class AccountForm(forms.ModelForm):

    class Meta:

        model = Account

        fields = [
            "customer",
            "account_type",
            "balance",
            "is_active"
        ]

        widgets = {

            'customer': forms.Select(attrs={
                'class': 'form-select'
            }),

            'account_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'account_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'balance': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


# -----------------------------
# Transaction Form
# -----------------------------
class TransactionForm(forms.ModelForm):

    class Meta:

        model = Transaction

        fields = "__all__"

        widgets = {

            'account': forms.Select(attrs={
                'class': 'form-select'
            }),

            'transaction_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'amount': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
        }



class DepositForm(forms.Form):

    account = forms.ModelChoiceField(
        queryset=Account.objects.filter(is_active=True)
    )

    amount = forms.DecimalField(max_digits=12, decimal_places=2)

    

class WithdrawForm(forms.Form):

    account = forms.ModelChoiceField(
        queryset=Account.objects.filter(is_active=True)
    )

    amount = forms.DecimalField(max_digits=12, decimal_places=2)

    


class TransferForm(forms.Form):

    sender = forms.ModelChoiceField(
        queryset=Account.objects.filter(is_active=True)
    )

    receiver = forms.ModelChoiceField(
        queryset=Account.objects.filter(is_active=True)
    )

    amount = forms.DecimalField(max_digits=12, decimal_places=2)

    description = forms.CharField(required=False)


# class TransferForm(forms.Form):

#     sender = forms.ModelChoiceField(
#         queryset=Account.objects.all(),
#         widget=forms.Select(attrs={"class": "form-select"})
#     )

#     receiver = forms.ModelChoiceField(
#         queryset=Account.objects.all(),
#         widget=forms.Select(attrs={"class": "form-select"})
#     )

#     amount = forms.DecimalField(
#         decimal_places=2,
#         max_digits=12,
#         widget=forms.NumberInput(attrs={
#             "class": "form-control",
#             "placeholder": "Enter Amount"
#         })
#     )

#     description = forms.CharField(
#         required=False,
#         widget=forms.Textarea(attrs={
#             "class": "form-control",
#             "rows": 3
#         })
#     )
# -----------------------------
# Loan Form
# -----------------------------

class LoanForm(forms.ModelForm):

    class Meta:

        model = Loan

        fields = "__all__"

        widgets = {

            "customer": forms.Select(attrs={
                "class": "form-select"
            }),

            "account": forms.Select(attrs={
                "class": "form-select"
            }),

            "loan_type": forms.Select(attrs={
                "class": "form-select"
            }),

            "amount": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            "interest_rate": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            "duration": forms.NumberInput(attrs={
                "class": "form-control"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),
        }