from django.shortcuts import render, redirect

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from .models import Product



# Ecommerce Home Page
def home(request):

    products = Product.objects.all()

    return render(request, "home.html", {
        "products": products
    })



# Register Page
def signup(request):

    if request.method == "POST":

        name = request.POST["name"]
        email = request.POST["email"]
        password = request.POST["password"]


        if User.objects.filter(email=email).exists():

            return render(request, "signup.html", {
                "error": "Email already registered"
            })


        User.objects.create_user(
            username=name,
            email=email,
            password=password
        )


        # Register → Login
        return redirect("/login/")


    return render(request, "signup.html")



# Login Page
def login_view(request):

    if request.method == "POST":

        email = request.POST["email"]
        password = request.POST["password"]


        try:

            user_obj = User.objects.get(email=email)


            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )


            if user is not None:

                login(request, user)

                # Login → Ecommerce Home
                return redirect("/home/")


            else:

                return render(request, "login.html", {
                    "error": "Invalid password"
                })


        except User.DoesNotExist:

            return render(request, "login.html", {
                "error": "Email not registered"
            })


    return render(request, "login.html")



# Logout
def logout_view(request):

    logout(request)

    return redirect("/")