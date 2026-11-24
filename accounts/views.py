from pyexpat.errors import messages
import secrets

from django.shortcuts import render
from django.http import HttpResponse
from .models import Account
from django.contrib.auth.hashers import check_password
from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum



# Create your views here.
def home(request):
    return render( request, 'accounts/home.html')


def login(request):
    error = ""

    if request.method == "POST":
        card_number = request.POST.get("card_number")
        pin = request.POST.get("pin")

        try:
            account = Account.objects.get(card_number=card_number)

            if check_password(pin, account.pin_hash):
                request.session["account_id"] = account.id
                return redirect("dashboard")

            error = "Invalid Card Number or PIN"

        except Account.DoesNotExist:
            error = "Invalid Card Number or PIN"

    return render(request, "accounts/login.html", {"error": error})

def logout(request):
    request.session.flush()
    return redirect("login")

def create_account(request):
    if request.method == "POST":
        name = request.POST.get("account_holder")
        balance = request.POST.get("balance")
        pin = request.POST.get("pin")

        # Form data check કરવો
        if not name or not balance or not pin or len(pin) != 4 or not pin.isdigit():
            return render(
                request,
                "accounts/create_account.html",
                {"error": "Please enter valid details and a 4-digit PIN."}
            )

        # Unique 4-digit Card Number generate કરવો
        card_number = str(secrets.randbelow(9000) + 1000)

        while Account.objects.filter(card_number=card_number).exists():
            card_number = str(secrets.randbelow(9000) + 1000)

        # Account database માં save કરવો
        account = Account.objects.create(
            account_holder=name,
            balance=float(balance),
            card_number=card_number,
            pin_hash=make_password(pin)
        )

        # Generated Card Number page પર બતાવવો
        return render(
            request,
            "accounts/create_account.html",
            {"card_number": account.card_number}
        )
    
    return render(request, "accounts/create_account.html")
    if request.method == "POST":
        name = request.POST.get("account_holder")
        balance = request.POST.get("balance")
        pin = request.POST.get("pin")

        # 4-digit unique Card Number generate કરવો
        card_number = str(secrets.randbelow(9000) + 1000)

        while Account.objects.filter(card_number=card_number).exists():
            card_number = str(secrets.randbelow(9000) + 1000)

        # PIN ને hash કરીને database માં save કરવો
        account = Account.objects.create(
            account_holder=name,
            balance=balance,
            card_number=card_number,
            pin_hash=make_password(pin)
        )

        return render(
            request,
            "accounts/create_account.html",
            {"card_number": account.card_number}
        )

    return render(request, "accounts/create_account.html")


def account_success(request):
    account_id = request.session.get("new_account_id")

    if not account_id:
        return redirect("home")

    account = Account.objects.get(id=account_id)

    return render(
        request,
        "accounts/account_success.html",
        {"account": account}
    )


def dashboard(request):
    account_id = request.session.get("account_id")

    if not account_id:
        return redirect("login")

    account = Account.objects.get(id=account_id)

    return render(
        request,
        "accounts/dashboard.html",
        {"account": account}
    )

def deposit(request):
    account_id = request.session.get("account_id")

    if not account_id:
        return redirect("login")

    account = Account.objects.get(id=account_id)

    if request.method == "POST":
        amount = float(request.POST.get("amount"))

        if amount <= 0:
            return render(request, "accounts/deposit.html", {
                "error": "Please enter a valid amount"
            })

        account.balance += amount
        account.save()

        messages.success(request, "Deposit Successful!")

        # return redirect("dashboard")

    return render(request, "accounts/deposit.html")



def withdraw(request):

    account_id = request.session.get("account_id")

    if not account_id:
        return redirect("login")

    account = Account.objects.get(id=account_id)

    if request.method == "POST":

        amount = float(request.POST.get("amount"))

        if amount <= 0:
            return render(request, "accounts/withdraw.html", {
                "error": "Please enter a valid amount"
            })

        if amount > account.balance:
            return render(request, "accounts/withdraw.html", {
                "error": "Insufficient Balance!"
            })

        account.balance -= amount
        account.save()

        messages.success(request, "Withdrawal Successful!")

        return redirect("dashboard")

    return render(request, "accounts/withdraw.html")



def balance(request):

    account_id = request.session.get("account_id")

    if not account_id:
        return redirect("login")

    account = Account.objects.get(id=account_id)

    return render(request, "accounts/balance.html", {
        "account": account
    })



def show_accounts(request):

    accounts = Account.objects.all()

    return render(request, 'accounts/show_accounts.html', {
        'accounts': accounts
    })



def admin_login(request):

    error = ""

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_superuser:

            auth_login(request, user)

            return redirect("admin_dashboard")

        else:
            error = "Invalid Admin Username or Password"

    return render(request, "accounts/admin_login.html", {
        "error": error
    })

@user_passes_test(lambda user: user.is_superuser, login_url='admin_login')
def admin_dashboard(request):

    accounts = Account.objects.all()

    return render(request, "accounts/admin_dashboard.html", {
        "accounts": accounts
    })

@user_passes_test(lambda user: user.is_superuser, login_url='admin_login')
def admin_dashboard(request):

    accounts = Account.objects.all()

    total_balance = accounts.aggregate(
        total=Sum('balance')
    )['total'] or 0

    return render(request, "accounts/admin_dashboard.html", {
        "accounts": accounts,
        "total_balance": total_balance
    })