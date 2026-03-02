from django.db import models

class Customer(models.Model):
    first_name=models.CharField(max_length=20)
    last_name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    mobile=models.CharField(max_length=10)
    password=models.CharField(max_length=200)

    # checking if email already exists or not

    def isexist(self):
        if Customer.objects.filter(email=self.email):
            return True
        return False
    
    #To check emmail id is matching or not
    @staticmethod
    def getemail(email):
        try:
            return Customer.objects.get(email=email)
        except:
            return False
