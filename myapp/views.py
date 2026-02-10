from django.shortcuts import redirect, render, get_object_or_404
from .forms import Blog_form
from .models import BlogModel
from django.http import Http404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login ,logout
from django.contrib.auth.decorators import login_required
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

@login_required 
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

@login_required
def delete(request, id = None):
    if request.method == 'POST':
        if id is None:
            raise Http404("Item not found")
        obj = get_object_or_404(BlogModel, id=id)
        obj.delete()
        return redirect('base')
    return render(request, 'myapp/remove.html')

def log_in(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user) 
            return redirect('base')
    else:
        form = AuthenticationForm()
    context = {
        'form': form
    }       
    return render(request, 'myapp/login.html', context = context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    context = {
        'form': form}
    return render(request, 'myapp/register.html', context = context)

def guest_login(request):
    guest_user, created = User.objects.get_or_create(
        username='guest'
    )
    guest_user.set_unusable_password()
    guest_user.save()

    login(request, guest_user)
    return redirect('base')

def log_out(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')