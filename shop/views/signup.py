# from django.shortcuts import render,redirect
# from django.http import HttpResponse
# # Create your views here.
# from shop.models.product import Product
# from shop.models.category import Category
# from django.contrib.auth.hashers import make_password,check_password
# from shop.models.customer import Customer
# from django.views import View

# # class based view

# class signup(View):
#     def get(self,request):
#         return render(request,"signup.html")
        


#     def post(self,request):
#         fn=request.POST['fn']
#         ln=request.POST['ln']
#         email=request.POST['email']
#         mobile=request.POST['mobile']
#         password=request.POST['password']
        
#         userdata=[fn,ln,email,mobile,password]
#         print(userdata)
#         uservalues={
#             'fn':fn,
#             'ln':ln,
#             'email':email,
#             'mobile':mobile

#         }

#         #storing object
#         customerdata=Customer(first_name=fn,last_name=ln,email=email,mobile=mobile,password=password)
        
    
#     #VALIDATION
#         error_msg=None
#         success_msg=None
#         if(not fn):
#             error_msg="FirstName should not be empty"
#         elif(not ln):
#             error_msg="LastName should not be empty"
#         elif(not email):
#             error_msg="Emailid should not be empty"
#         elif(not mobile):
#             error_msg="mobile number should notbe empty"
#         elif(not password):
#             error_msg="password should not be empty"
#         elif(customerdata.isexist()):
#             error_msg="Email Aready Exists"
#         if (not error_msg):
#             customerdata.password=make_password(customerdata.password)
#             success_msg="Account Created Successfully"
#             customerdata.save()
#             msg={'success':success_msg}
#             return render(request,'signup.html',msg)
#         else:
#             msg={'error':error_msg,'value':uservalues}

#         msg={'error':error_msg,'success':success_msg}
#         return render(request,"signup.html",msg)
        


from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

class Signup(View):

    def get(self, request):
        return render(request, "signup.html")

    def post(self, request):
        fn = request.POST['fn']
        ln = request.POST['ln']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=email).exists():
            return render(request, "signup.html", {
                'error': "Email already exists"
            })

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=fn,
            last_name=ln
        )

        return redirect('login')