from django.shortcuts import render
from django.http import HttpResponse
from .models import Accountmodel

def home(request):
    return render(request, "homepage.html")

def createaccount(request):
    return render(request, "createform.html")

def createform(request):
    
    if request.method == "POST":
        acc = request.POST.get("accnum")
        name = request.POST.get("name")
        balance = request.POST.get("balance")
        
        
        Accountmodel.objects.create(accountnumber=acc, holder_name=name, balance=balance)
        print("Account creation successful")
        return HttpResponse("<h1>Succesfully Account Created</h1>")
        
    return render(request, "homepage.html")

def accountdetails(request):
    if request.method == "POST":
        acc_number = request.POST.get("accountNumber")
        try:
            userobject = Accountmodel.objects.get(accountnumber=acc_number)
            return render(request, "UserDetails.html", {"user": userobject})
        except Accountmodel.DoesNotExist:
            return HttpResponse("<h1>Account not found</h1>")

def moneytransfer(request):
    return render(request, "moneytransfer.html")

def tranferfunc(request):
    if request.method == "POST":
        toacc = request.POST.get("toacc")
        frmacc = request.POST.get("fromacc")
        amount = int(request.POST.get("amount"))
        
        try:
            to_acc = Accountmodel.objects.get(accountnumber=toacc)
            frm_acc = Accountmodel.objects.get(accountnumber=frmacc)
        except Accountmodel.DoesNotExist:
            return HttpResponse("<h1>Invalid Account Number</h1>")
        
        if frm_acc.balance < amount:
            return HttpResponse("<h1>Insufficient Balance</h1>")
        
        to_acc.balance += amount
        frm_acc.balance -= amount
        to_acc.save()
        frm_acc.save()

        return render(request, "homepage.html")

def deposit(request):
    if request.method == "POST":
        acc_num = request.POST.get("accnum")
        amount = int(request.POST.get("amount"))

        try:
            account = Accountmodel.objects.get(accountnumber=acc_num)
        except Accountmodel.DoesNotExist:
            return HttpResponse("<h1>Account not found</h1>")
        
        account.balance += amount
        account.save()

        return HttpResponse(f"<h1>Deposit Successful. New Balance: {account.balance}</h1>")
    
    return render(request, "deposite.html")




def withdraw(request):
    if request.method == "POST":
        acc_num = request.POST.get("accnum")
        amount = int(request.POST.get("amount"))

        try:
            account = Accountmodel.objects.get(accountnumber=acc_num)
        except Accountmodel.DoesNotExist:
            return HttpResponse("<h1>Account not found</h1>")

        if account.balance < amount:
            return HttpResponse("<h1>Insufficient Balance</h1>")
        
        account.balance -= amount
        account.save()

        return HttpResponse(f"<h1>Withdrawal Successful. New Balance: {account.balance}</h1>")
    
    return render(request, "withdraw.html")







