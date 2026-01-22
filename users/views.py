from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpResponse
# Create your views here.

#
# def register(request):
#     return HttpResponse("Register page")
# def userlogin(request):
#     return HttpResponse("userlogin page")
# def userlogout(request):
#     return HttpResponse('userlogout page')


#
# def register(request):
#     return render(request,'register.html')
# def userlogin(request):
#     return render(request,'userlogin.html')
# def userlogout(request):
#     return redirect('users:userlogin')
from django.views import View

from users.forms import SignupForm

from users.forms import LoginForm

class Register(View):
  def post(self,request):
    form_instance=SignupForm(request.POST,request.FILES)
    if(form_instance.is_valid()):
      form_instance.save()

      return redirect('users:userlogin')

  def get(self,request):
    form_instance=SignupForm()
    context={'form':form_instance}
    return render(request,'register.html',context)
class Userlogin(View):
  def post(self,request):
     form_instance=LoginForm(request.POST)
     if form_instance.is_valid():
       data=form_instance.cleaned_data
       print(data)
       u=data['username'] #reads the username from cleaned data and assigns to variable u
       p=data['password'] #reads the password from cleaned data and assigns to variable p
       user=authenticate(username=u,password=p)
       if user:
          login(request,user)
          return redirect('books:home')
       else:
         messages.error(request, "Invalid user credentials")
         return redirect('users:userlogin')

  def get(self,request):
    form_instance=LoginForm()
    context={'form':form_instance}
    return render(request,'userlogin.html',context)
class Userlogout(View):
  def get(self,request):
    logout(request)
    return redirect('users:userlogin')