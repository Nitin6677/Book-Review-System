from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.forms import PasswordResetForm


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('signin')

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account Signin successfully.")
            return redirect('signin')
    else:
        form = UserCreationForm()

    return render(request, "auth_app/signup_form.html", {"form": form})


def signin_view(request):
    if request.user.is_authenticated:
        return redirect('book_list')

    if request.method == "POST":
        form = AuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('book_list')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, "auth_app/signin.html", {"form": form})


def signout_view(request):
    logout(request)
    return redirect('signin')

def forgot_password_view(request):
    if request.method == "POST":
        form = PasswordResetForm(request.POST)

        if form.is_valid():
            form.save(
                request=request,
                email_template_name="account/password_reset_email.html",
                subject_template_name="account/password_reset_subject.txt",
            )
            messages.success(
                request,
                "If an account exists with that email address, a password reset link has been sent."
            )
            return redirect("signin")
    else:
        form = PasswordResetForm()

    return render(request, "auth_app/forgot_password.html", {"form": form})