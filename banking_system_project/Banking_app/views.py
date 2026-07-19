from .models import Account
from .forms import AccountForm
from django.http import JsonResponse
from django.views import View
import json
from django.views.generic import ListView
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from django.views.generic import DetailView
from django.views import View
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)

from .models import Customer
from .forms import CustomerForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.db.models import Q, Sum
from django.db.models import Q
from .models import *
from .forms import *
from django.urls import reverse_lazy


from django.views.generic import TemplateView
from .forms import TransferForm
from .models import Account, Transaction
from django.views.generic import TemplateView
from django.contrib.auth.models import User
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth import views as auth_views

class RegisterView(View):

    def get(self, request):
        return render(request, "Banking_app/register.html")


@login_required(login_url='banking:login')
def dashboard(request):
    customer_count = Customer.objects.count()
    account_count = Account.objects.count()
    transaction_count = Transaction.objects.count()

    total_balance = Account.objects.aggregate(
        total=Sum('balance')
    )['total'] or 0

    context = {
        'customer_count': customer_count,
        'account_count': account_count,
        'transaction_count': transaction_count,
        'total_balance': total_balance,
    }

    return render(request, 'Banking_app/dashboard.html', context)



from django.db.models import Sum
from .models import Customer, Account, Transaction

def dashboard(request):
    customer_count = Customer.objects.count()
    account_count = Account.objects.count()
    transaction_count = Transaction.objects.count()

    total_balance = Account.objects.aggregate(
        total=Sum('balance')
    )['total'] or 0

    context = {
        'customer_count': customer_count,
        'account_count': account_count,
        'transaction_count': transaction_count,
        'total_balance': total_balance,
    }

    return render(request, 'Banking_app/dashboard.html', context)

class RoleBasedLoginView(LoginView):
    template_name = "registration/login.html"

    def form_invalid(self, form):
        print(form.errors)   # Check terminal output
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy("banking:dashboard")

    

from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                "✅ Login Successful. Welcome to Banking Management System."
            )

            return redirect("banking:dashboard")

        else:

            messages.error(
                request,
                "❌ Invalid Username or Password. Please try again."
            )

    return render(request, "registration/login.html")

def forgot_password(request):

    if request.method == "POST":

        username = request.POST.get("username")

        messages.info(
            request,
            "Password reset feature is under development."
        )

    return render(
        request,
        "registration/forgot_password.html"
    )

from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    messages.success(request, "✅ You have been logged out successfully.")
    return redirect('banking:login')

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "Banking_app/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["user"] = self.request.user

        if hasattr(self.request.user, "userprofile"):
            context["profile"] = self.request.user.userprofile

        return context



import json

from django.http import JsonResponse
from django.views import View


class ChatbotAPIView(View):

    def post(self, request):

        try:
            data = json.loads(request.body)

            message = data.get("message", "").lower().strip()

            if not message:
                return JsonResponse({
                    "reply": "Please enter your message."
                })


            if any(word in message for word in ["hi", "hello", "hey"]):

                reply = "👋 Hello! Welcome to Smart Banking Assistant. How can I help you?"


            elif "deposit" in message or "deposite" in message:

                reply = """
To deposit money:
1. Open Accounts.
2. Select an account.
3. Click Deposit.
4. Enter amount.
5. Click Submit.
"""


            elif "withdraw" in message:

                reply = """
To withdraw money:
1. Open Accounts.
2. Select your account.
3. Click Withdraw.
4. Enter amount.
5. Submit.
"""


            elif "transfer" in message:

                reply = """
To transfer money:
1. Open Accounts.
2. Select account.
3. Click Transfer.
4. Select receiver.
5. Enter amount.
6. Submit.
"""


            elif "balance" in message:

                reply = "Open Accounts → Account Details to check your current balance."


            elif "loan" in message:

                reply = "Go to the Loans section to apply for or manage a loan."


            elif "customer" in message:

                reply = "Open Customers page to manage customers."


            elif "account" in message:

                reply = "Open Accounts page to create or manage accounts."


            else:

                reply = """
I can help you with:
• Deposit
• Withdraw
• Transfer
• Balance
• Loan
• Customer
• Account
"""


            return JsonResponse({
                "reply": reply
            })


        except Exception as e:

            return JsonResponse({
                "reply": "Sorry! Something went wrong.",
                "error": str(e)
            })
# -----------------------------
# Customer List
# -----------------------------
class CustomerListView(LoginRequiredMixin, ListView):
    model = Customer
    template_name = "Banking_app/customer_list.html"
    context_object_name = "customers"
    paginate_by = 10

    def get_queryset(self):

        queryset = Customer.objects.all()
        search = self.request.GET.get("search")

        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search) |
                Q(phone__icontains=search)
            )

        return queryset.order_by("-created_at")


# -----------------------------
# Add Customer
# -----------------------------
class CustomerCreateView(LoginRequiredMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = "Banking_app/customer_form.html"
    success_url = reverse_lazy("banking:customer-list")

    def form_valid(self, form):
        messages.success(self.request, "Customer added successfully.")
        return super().form_valid(form)


# -----------------------------
# Edit Customer
# -----------------------------
class CustomerUpdateView(LoginRequiredMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = "Banking_app/customer_form.html"
    success_url = reverse_lazy("banking:customer-list")

    def form_valid(self, form):
        messages.success(self.request, "Customer updated successfully.")
        return super().form_valid(form)


# -----------------------------
# Delete Customer
# -----------------------------
class CustomerDeleteView(LoginRequiredMixin, DeleteView):
    model = Customer
    template_name = "Banking_app/customer_confirm_delete.html"
    success_url = reverse_lazy("banking:customer-list")

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Customer deleted successfully.")
        return super().delete(request, *args, **kwargs)


# -----------------------------
# Customer Profile
# -----------------------------
class CustomerProfileView( DetailView):
    model = Customer
    template_name = "Banking_app/customer_profile.html"
    context_object_name = "customer"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        customer = self.get_object()

        context["accounts"] = customer.accounts.all()

        return context


class AccountListView(LoginRequiredMixin, ListView):

    model = Account

    template_name = "Banking_app/account_list.html"

    context_object_name = "accounts"

    paginate_by = 10

    def get_queryset(self):

        queryset = Account.objects.select_related("customer")

        search = self.request.GET.get("search")

        if search:

            queryset = queryset.filter(

                Q(account_number__icontains=search) |

                Q(customer__first_name__icontains=search) |

                Q(customer__last_name__icontains=search)

            )

        return queryset.order_by("-created_at")


class AccountCreateView(LoginRequiredMixin, CreateView):

    model = Account

    form_class = AccountForm

    template_name = "Banking_app/account_form.html"

    success_url = reverse_lazy("banking:account-list")

    def get_initial(self):
        initial = super().get_initial()
        customer_id = self.request.GET.get("customer")
        if customer_id:
            initial["customer"] = customer_id
        return initial

    def form_valid(self, form):

        messages.success(
            self.request,
            "Account created successfully."
        )

        return super().form_valid(form)

class AccountUpdateView(LoginRequiredMixin, UpdateView):

    model = Account

    form_class = AccountForm

    template_name = "Banking_app/account_form.html"

    success_url = reverse_lazy("banking:account-list")


class AccountDeleteView(LoginRequiredMixin, DeleteView):

    model = Account

    template_name = "Banking_app/account_confirm_delete.html"

    success_url = reverse_lazy("banking:account-list")


class AccountDetailView(LoginRequiredMixin, DetailView):

    model = Account

    template_name = "Banking_app/account_details.html"

    context_object_name = "account" 

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["transactions"] = Transaction.objects.filter(
            account=self.object
        ).order_by("-transaction_date")[:10]

        return context   




class TransactionCreateView(LoginRequiredMixin, CreateView):

    model = Transaction

    form_class = TransactionForm

    template_name = "Banking_app/transaction_form.html"

    success_url = reverse_lazy("banking:transaction-list")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Transaction Completed Successfully."
        )

        return super().form_valid(form)


class TransactionListView(LoginRequiredMixin, ListView):

    model = Transaction
    template_name = "Banking_app/transaction_list.html"
    context_object_name = "transactions"
    paginate_by = 10

    def get_queryset(self):

        queryset = Transaction.objects.select_related(
            "account",
            "account__customer"
        )

        search = self.request.GET.get("search")
        transaction_type = self.request.GET.get("type")
        start = self.request.GET.get("start")
        end = self.request.GET.get("end")

        if search:
            queryset = queryset.filter(
                Q(account__account_number__icontains=search) |
                Q(account__customer__first_name__icontains=search) |
                Q(account__customer__last_name__icontains=search)
            )

        if transaction_type:
            queryset = queryset.filter(
                transaction_type=transaction_type
            )

        if start:
            queryset = queryset.filter(
                transaction_date__date__gte=start
            )

        if end:
            queryset = queryset.filter(
                transaction_date__date__lte=end
            )

        return queryset.order_by("-transaction_date")   

class TransactionDeleteView(LoginRequiredMixin, DeleteView):
    model = Transaction
    template_name = "Banking_app/transaction_confirm_delete.html"
    success_url = reverse_lazy("banking:transaction-list")


class TransferView(LoginRequiredMixin, View):

    template_name = "Banking_app/transfer_form.html"

    def get(self, request):

        return render(request, self.template_name, {
            "form": TransferForm()
        })

    @transaction.atomic
    def post(self, request):

        form = TransferForm(request.POST)

        if form.is_valid():

            sender = form.cleaned_data["sender"]

            receiver = form.cleaned_data["receiver"]

            amount = form.cleaned_data["amount"]

            description = form.cleaned_data["description"]

            if sender == receiver:

                messages.error(request, "Accounts cannot be the same.")

                return render(request, self.template_name, {"form": form})

            if sender.balance < amount:

                messages.error(request, "Insufficient Balance.")

                return render(request, self.template_name, {"form": form})

            sender.balance -= amount

            receiver.balance += amount

            sender.save()

            receiver.save()

            Transaction.objects.create(

                account=sender,

                transaction_type="Withdraw",

                amount=amount,

                description=f"Transferred to {receiver.account_number}. {description}"

            )

            Transaction.objects.create(

                account=receiver,

                transaction_type="Deposit",

                amount=amount,

                description=f"Received from {sender.account_number}. {description}"

            )

            messages.success(request, "Money Transferred Successfully")

            return redirect("banking:account-list")

        return render(request, self.template_name, {"form": form}) 


class DepositView(LoginRequiredMixin, View):

    template_name = "Banking_app/deposit_form.html"

    def get(self, request):
        form = DepositForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = DepositForm(request.POST)

        if form.is_valid():
            account = form.cleaned_data["account"]
            amount = form.cleaned_data["amount"]
            

            # account.balance += amount
            # account.save()

            Transaction.objects.create(
                account=account,
                transaction_type="Deposit",
                amount=amount,
                description="Cash Deposit"
            )

            messages.success(request, "Amount Deposited Successfully")
            return redirect("banking:account-list")

        return render(request, self.template_name, {"form": form})

class WithdrawView(LoginRequiredMixin, View):

    template_name = "Banking_app/withdraw_form.html"

    def get(self, request):
        form = WithdrawForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = WithdrawForm(request.POST)

        if form.is_valid():
            account = form.cleaned_data["account"]
            amount = form.cleaned_data["amount"]

            if account.balance < amount:
                messages.error(request, "Insufficient Balance")
                return render(request, self.template_name, {"form": form})

            # account.balance -= amount
            # account.save()

            Transaction.objects.create(
                account=account,
                transaction_type="Withdraw",
                amount=amount,
                description="Cash Withdraw"
            )

            messages.success(request, "Amount Withdrawn Successfully")
            return redirect("banking:account-list")

        return render(request, self.template_name, {"form": form})
    
class AccountStatementView(LoginRequiredMixin, DetailView):

    model = Account

    template_name = "Banking_app/account_statement.html"

    context_object_name = "account"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["transactions"] = Transaction.objects.filter(
            account=self.object
        ).order_by("-transaction_date")

        return context   

class LoanListView(LoginRequiredMixin, ListView):

    model = Loan

    template_name = "Banking_app/loan_list.html"

    context_object_name = "loans"

    paginate_by = 10

    def get_queryset(self):

        queryset = Loan.objects.select_related(
            "customer",
            "account"
        )

        search = self.request.GET.get("search")

        if search:

            queryset = queryset.filter(

                Q(customer__first_name__icontains=search)|

                Q(customer__last_name__icontains=search)|

                Q(account__account_number__icontains=search)|
                Q(loan_type__icontains=search) |
                Q(status__icontains=search)

            )

        return queryset.order_by("created_at")


class LoanCreateView(LoginRequiredMixin, CreateView):

    model = Loan

    form_class = LoanForm

    template_name = "Banking_app/loan_form.html"

    success_url = reverse_lazy("banking:loan-list")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Loan Added Successfully."
        )

        return super().form_valid(form)


class LoanUpdateView(LoginRequiredMixin, UpdateView):

    model = Loan

    form_class = LoanForm

    template_name = "Banking_app/loan_form.html"

    success_url = reverse_lazy("banking:loan-list")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Loan Updated Successfully."
        )

        return super().form_valid(form)


class LoanDeleteView(LoginRequiredMixin, DeleteView):

    model = Loan

    template_name = "Banking_app/loan_confirm_delete.html"

    success_url = reverse_lazy("banking:loan-list")

    def delete(self, request, *args, **kwargs):

        messages.success(
            request,
            "Loan Deleted Successfully."
        )

        return super().delete(request, *args, **kwargs)    


from django.views.generic import DetailView
from .models import Loan


class LoanDetailView(DetailView):

    model = Loan

    template_name = "Banking_app/loan_detail.html"

    context_object_name = "loan"