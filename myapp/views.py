from pyexpat.errors import messages
from django.shortcuts import redirect, render, get_object_or_404
from .forms import Blog_form
from .models import BlogModel
from django.http import Http404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
# Create your views here.

def home(request):
    data = BlogModel.objects.all()
    if request.method == "POST":
        form = Blog_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('base')
    else:
        form = Blog_form()        
    context = {
        'form': form
        ,'data':data
    }
    return render(request, 'myapp/base.html', context = context)

def read(request, id = None):
    if id is None:
        raise Http404("Item not found")
    obj = get_object_or_404(BlogModel, id=id)
    context = {
        'obj': obj
    }
    return render(request, 'myapp/read.html', context=context)


def append(request, id = None):
    if id is None:
        raise Http404("Item not found")
    obj = get_object_or_404(BlogModel, id=id)
    if request.method == "POST":
        form = Blog_form(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('base') 
    else:
        form = Blog_form(instance=obj)
    context = {
        'form': form
    }
    return render(request, 'myapp/append.html', context=context)


def delete(request, id = None):
    if request.method == 'POST':
        if id is None:
            raise Http404("Item not found")
        obj = get_object_or_404(BlogModel, id=id)
        obj.delete()
        return redirect('base')
    return render(request, 'myapp/remove.html')




def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.filter(username=username)
        
        if user.exists():
            messages.info(request, "Username already taken!")
            return redirect('/register/')
        
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username   
        )
        
        user.set_password(password)
        user.save()
        
        messages.info(request, "Account created Successfully!")
        return redirect('/register/')
    
    return render(request, 'register.html')