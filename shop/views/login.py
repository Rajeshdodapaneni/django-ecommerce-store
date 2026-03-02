from django.shortcuts import render,redirect
from django.http import HttpResponse
# Create your views here.
from shop.models.product import Product
from shop.models.category import Category
from django.contrib.auth.hashers import make_password,check_password
from shop.models.customer import Customer
from django.views import View

# # class based view

# class login(View):
#     def get(self,request):
#         return render(request,'login.html')


#     def post(self,request):
#         email=request.POST['email']
#         password=request.POST['password']

#         # To check email found or not
#         users=Customer.getemail(email)
#         error_msg=None
#         if users:
#             # if email found check password
#             check=check_password(password,users.password)
#             #if password found
#             if check:
#                 return redirect('/')
#             else:
#                 error_msg="password is incorrect"
#                 msg={'error':error_msg}
#                 return render(request,'login.html',msg)
#         else:
#             error_msg="Email is incorrect"
#             msg={'error':error_msg}
#             return render(request,'login.html',msg)



# from django.contrib.auth import authenticate, login
# from django.shortcuts import render, redirect

# def login_view(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)

#             next_url = request.GET.get('next')
#             if next_url:
#                 return redirect(next_url)   # 🔥 GO BACK TO CART
#             return redirect('home')

#         else:
#             return render(request, 'login.html', {
#                 'error': 'Invalid username or password'
#             })

#     return render(request, 'login.html')


from django.contrib.auth import authenticate, login

class LoginView(View):

    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid credentials'
            })