from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


def register_view(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user_obj = form.save()
        return redirect("/login")  
    context = {"form": form}# Redirect to homepage after registration
    return render(request, "accounts/register.html", {"form": form})

# LOGIN VIEW
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()   # ✅ FIXED
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            login(request, user)
            return redirect("/")  
    else:
        form = AuthenticationForm(request)
    context = {
        "form": form
    }# redirect to homepage after login1``

# LOGOUT VIEW
@login_required
def logout_view(request):
    logout(request)
    return redirect("/login/")  # redirect to login page after logout

# REGISTER VIEW (basic placeholder)
def register_view(request):
    return render(request, "accounts/register.html")
