from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

from .forms import LoginForm, SignupForm


def login_view(request):
    form = LoginForm()

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            # NOTE This works because your CustomUser uses email as USERNAME_FIELD
            user = authenticate(request, email=email, password=password)

            if user is not None:
                login(request, user)
                return redirect("home") # Redirect to a home page or dashboard

            messages.error(request, "Invalid email or password.")

    return render(request, "login.html", {"form": form})


def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Account created successfully. Please log in."
            )
            return redirect("login")
    else:
        form = SignupForm()

    return render(request, "signup.html", {"form": form})
