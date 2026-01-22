from django.shortcuts import render,redirect
from django.http import HttpResponse

from books.forms import BookForm
from books.models import Book

from django.template.context_processors import request


# Create your views here.

# def home(request):
#     return HttpResponse("Home page")
#
# def addbooks(request):
#     return HttpResponse("addbooks")
#
# def viewbooks(request):
#     return HttpResponse("viewbooks")


# def home(request):
#     context={'name':'Gopika','age':21}
#     return render(request,'home.html',context)
from django.views import View
class Home(View):
    def get(self,request):
        return render(request, 'home.html')

# def addbooks(request):
#     if (request.method == 'GET'):
#         form_instance = BookForm()
#         context = {'form': form_instance}
#         return render(request, 'addbooks.html', context)
#     if (request.method == 'POST'):
#         print(request.POST)
#         print(request.FILES)
#         form_instance = BookForm(request.POST,request.FILES)
#         if (form_instance.is_valid()):
#             # data = form_instance.cleaned_data
#             # b = Book.objects.create(**data)
#             # b.save()
#             form_instance.save()
#         return redirect('books:viewbooks')
class Addbooks(View):
     def get(self,request):
            form_instance = BookForm()
            context = {'form': form_instance}
            return render(request, 'addbooks.html', context)
     def post(self,request):
            form_instance = BookForm(request.POST, request.FILES)
            if (form_instance.is_valid()):
         #             # data = form_instance.cleaned_data
         #             # b = Book.objects.create(**data)
         #             # b.save()
               form_instance.save()
               return redirect('books:viewbooks')
# def viewbooks(request):
#     b=Book.objects.all()
#     print(b)
#     context={'books':b}
#     return render(request,'viewbooks.html',context)
class Viewbooks(View):
     def get(self,request):
         b = Book.objects.all()
         print(b)
         context = {'books': b}
         return render(request, 'viewbooks.html', context)

# def detail(request,i):
#     if (request.method=="GET"):
#         b=Book.objects.get(id=i)
#         context={'book':b}
#         return render(request,'detail.html',context)

class Detail(View):
    def get(self,request,i):

        if (request.method == "GET"):
            b = Book.objects.get(id=i)
            context = {'book': b}
            return render(request, 'detail.html', context)

# def delete(request,i):
#     if (request.method=="GET"):
#         b=Book.objects.get(id=i)
#         b.delete()
#         return redirect('books:viewbooks')

class Delete(View):
    def get(self,request, i):

            b = Book.objects.get(id=i)
            b.delete()
            return redirect('books:viewbooks')


# def edit(request,i):
#
#     if (request.method == 'POST'):
#         b=Book.objects.get(id=i)
#         form_instance = BookForm(request.POST,request.FILES,instance=b)
#         if (form_instance.is_valid()):
#
#             form_instance.save()
#         return redirect('books:viewbooks')
#     if (request.method == "GET"):
#         b=Book.objects.get(id=i)
#         form_instance = BookForm(instance=b)
#         context = {'form': form_instance}
#         return render(request,'edit.html',context)
class Edit(View):
     def post(self,request,i):


        b=Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b)
        if (form_instance.is_valid()):

            form_instance.save()
        return redirect('books:viewbooks')
     def get(self,request,i):
        b=Book.objects.get(id=i)
        form_instance = BookForm(instance=b)
        context = {'form': form_instance}
        return render(request,'edit.html',context)
from django.db.models import Q
class Search(View):
    def get(self,request):

        query =request.GET['q']
        if query:
            b=Book.objects.filter(Q(title__icontains=query)|
                                  Q(author__icontains=query)|
                                  Q(price__icontains=query)|
                                  Q(language__icontains=query))

            context={'books':b}
            return render(request,"search.html",context)