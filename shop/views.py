# from django.shortcuts import render,redirect
# from django.http import HttpResponse
# # Create your views here.

# from django.contrib.auth import logout
# from django.contrib import messages   
# from django.views import View




# def logoutview(request):
#     logout(request)
#     messages.success(request, "You have been logged out.")
#     return redirect('home')


from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)   # 🔥 GO BACK TO CART
            return redirect('home')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')