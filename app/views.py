from django.shortcuts import render, HttpResponse, redirect
from .models import TodoItem
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, RegistFrom
def list(request):
    items = TodoItem.objects.all()
    return render(request, "todo.html", {"items": items})
# Create your views /here.



def sign_up(request):
    if (request.method == "POST"):
        form = LoginForm(request.POST)
        if ( form.is_valid()):
            username = form.cleaned_data['login']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect(profile)
            else:
                form.add_error(None, "Неверный логин или пароль")
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})
def logout_view(request):
    logout(request)
    return redirect('/')

def registry(request):
    if (request.method == "POST"):
        form = RegistFrom(request.POST)
        if(form.is_valid()):
            user = form.save()
            login(request, user)
            return redirect("/profile")
    else:
        form = RegistFrom()
    return render(request, "registration.html", {"form": form})

def home(request):
    print(request)
    return render(request, "home.html")


def profile(request):
    print(request.user.is_authenticated)
    if request.user.is_authenticated:
        return render(request, "profile.html", {
            "username": request.user.username,
            "name": request.user.first_name
        })
    else:
        return redirect("/login")
