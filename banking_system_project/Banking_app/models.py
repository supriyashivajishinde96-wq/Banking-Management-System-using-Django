from django.db import models
from django.contrib.auth.models import User
import random
import string
from decimal import Decimal
from django.core.exceptions import ValidationError


from django.db import models
from django.contrib.auth.models import User


class ChatMessage(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    message = models.TextField()

    response = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.message[:30]}"


class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('teller', 'Teller'),
        ('customer', 'Customer'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default= "customer")
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username




class Customer(models.Model):

    GENDER = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)

    gender = models.CharField(max_length=10, choices=GENDER)

    dob = models.DateField()

    address = models.TextField()

    aadhaar_number = models.CharField(max_length=12, unique=True)

    pan_number = models.CharField(max_length=10, unique=True)

    photo = models.ImageField(
        upload_to='customers/',
        blank=True,
        null=True
    )

    kyc_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Account(models.Model):

    ACCOUNT_TYPES = (
        ('Savings', 'Savings'),
        ('Current', 'Current'),
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='accounts'
    )

    account_number = models.CharField(max_length=15, unique=True,editable=False)

    account_type = models.CharField(
        max_length=20,
        choices=ACCOUNT_TYPES
    )

    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
   

    def generate_account_number():
       return str(random.randint(1000000000, 9999999999))

    def save(self, *args, **kwargs):

        if not self.account_number:

            while True:

                number = "AC" + ''.join(
                    random.choices(string.digits, k=10)
                )

                if not Account.objects.filter(account_number=number).exists():
                    self.account_number = number
                    break

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.account_number} - {self.customer}"


class Transaction(models.Model):

    TRANSACTION_TYPES = (
        ('Deposit', 'Deposit'),
        ('Withdraw', 'Withdraw'),
        ('Transfer', 'Transfer'),
    )

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name='transactions'
    )

    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    description = models.TextField(blank=True)

    transaction_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        if self.pk is None:

            if self.transaction_type == "Deposit":
                self.account.balance += self.amount

            elif self.transaction_type == "Withdraw":

                if self.account.balance < self.amount:
                    raise ValidationError(
                        "Insufficient Balance"
                    )

                self.account.balance -= self.amount

            self.account.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.account.account_number} - {self.transaction_type}"



from decimal import Decimal

class Loan(models.Model):

    LOAN_TYPES = (

        ("Home", "Home Loan"),

        ("Personal", "Personal Loan"),

        ("Vehicle", "Vehicle Loan"),

        ("Education", "Education Loan"),

        ("Business", "Business Loan"),

    )

    STATUS = (

        ("Pending", "Pending"),

        ("Approved", "Approved"),

        ("Rejected", "Rejected"),

        ("Closed", "Closed"),

    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="loans"
    )

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name="loans"
    )

    loan_type = models.CharField(
        max_length=20,
        choices=LOAN_TYPES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    duration = models.IntegerField(
        help_text="Loan Duration in Months"
    )

    emi = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="Pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_emi(self):

        principal = float(self.amount)

        rate = float(self.interest_rate) / (12 * 100)

        months = self.duration

        if rate == 0:

            return principal / months

        emi = (
            principal
            * rate
            * ((1 + rate) ** months)
        ) / (
            ((1 + rate) ** months) - 1
        )

        return round(emi, 2)

    def save(self, *args, **kwargs):

        self.emi = self.calculate_emi()

        super().save(*args, **kwargs)

    def __str__(self):

        return f"{self.customer} - {self.loan_type}"