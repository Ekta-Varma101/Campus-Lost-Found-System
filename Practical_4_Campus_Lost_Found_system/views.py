from django.shortcuts import render,redirect
from .signupform import SignupForm 
from .loginform import LoginForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from Lost_item.models import Lost_items
from Found_item.models import Found_items
from django.db.models import Q

def home(request):
    return render(request,"home.html")

def register(request):
    if(request.method=="POST"):
        myform=SignupForm(request.POST)
        context={
            "myform":myform
        }

        if(myform.is_valid()):
            user=myform.save(commit=False)
            user.set_password(
                myform.cleaned_data['password']
            )
            user.save()
            login(request,user)
            return redirect("dashboard")  
    else:
        myform=SignupForm
        context={
            "myform":myform
        }
    return render(request,"register.html",context)

def login_user(request):
    if(request.method=="POST"):
        myform=LoginForm(request.POST)
        context={
                    "myform":myform
                }

        if(myform.is_valid()):
            username=myform.cleaned_data['username']
            password=myform.cleaned_data['password']

            user=authenticate(
                request,
                username=username,
                password=password
            )

            if(user is not None):
                login(request,user)
                return redirect("dashboard")
            else:
                myform.add_error(
                    None,
                    "Invalid User"
                )

    else:
        myform=LoginForm
        context={
            "myform":myform
        }
    return render(request,"login.html",context)

@login_required
def dashboard(request):
    total_lost=Lost_items.objects.all().count()
    total_found=Found_items.objects.all().count()
    lost=Lost_items.objects.filter(user_id=request.user)
    found=Found_items.objects.filter(user_id=request.user)
    my_report=lost.count()+found.count()
    electronics_lost=Lost_items.objects.filter(category="Electronics")
    electronics_found=Found_items.objects.filter(category="Electronics")
    books_lost=Lost_items.objects.filter(category="Books")
    books_found=Found_items.objects.filter(category="Books")
    bags_lost=Lost_items.objects.filter(category="Bags")
    bags_found=Found_items.objects.filter(category="Bags")
    clothes_lost=Lost_items.objects.filter(category="Clothes")
    clothes_found=Found_items.objects.filter(category="Clothes")
    other_lost=Lost_items.objects.filter(category="Other")
    other_found=Found_items.objects.filter(category="Other")
    electronics_count=electronics_lost.count()+electronics_found.count()
    books_count=books_lost.count()+books_found.count()
    bags_count=bags_lost.count()+bags_found.count()
    clothes_count=clothes_lost.count()+clothes_found.count()
    other_count=other_lost.count()+other_found.count()
    lost_resolved=Lost_items.objects.filter(status="Found").count()
    found_resolved=Found_items.objects.filter(status="Returned").count()
    total_resolved=lost_resolved+found_resolved
    recent_lost=Lost_items.objects.all().order_by('-id')[:2]
    recent_found=Found_items.objects.all().order_by('-id')[:2]
    context={
        "total_lost":total_lost,
        "total_found":total_found,
        "lost":lost,
        "found":found,
        "my_report":my_report,
        "electronics_count":electronics_count,
        "books_count":books_count,
        "bags_count":bags_count,
        "clothes_count":clothes_count,
        "others_count":other_count,
        "total_resolved":total_resolved,
        "recent_lost":recent_lost,
        "recent_found":recent_found,
    }
    


    return render(request,"dashboard.html",context)

def search_items(request):
    try:
        if(request.method=="POST"):
            s=request.POST.get("s")
            c=request.POST.get("c")
            print(c,"1")
            if(c=="Search Found"):
                print(c,"2")
                return redirect("search_infound",name=s)
            else:
                print(c,"3")
                return redirect("search_inlost",name=s)
    except:
        pass
    return render(request,"search_items.html")

def search_inlost(request,name):


    data=Lost_items.objects.filter(item_name=name)| Lost_items.objects.filter(category=name)
    context={
        "lost":"lost",
        "data":data
    }
    if not data.exists():
        context={
            "error":"Not Lost items with this name and category"
        }
    return render(request,"search.html",context)

def search_infound(request,name):
    
    data=Found_items.objects.filter(item_name=name)| Found_items.objects.filter(category=name)
    context={
        "found":"found",
        "data":data
    }
    if not data.exists():
        context={
            "error":"Not Found items with this name and category"
        }
    return render(request,"search.html",context)

def myreport(request):
    lost_data=Lost_items.objects.filter(user_id=request.user)
    found_data=Found_items.objects.filter(user_id=request.user)
    context={
        "lost_data":lost_data,
        "found_data":found_data
    }
    return render(request,"myreport.html",context)

def logout_user(request):
    logout(request)
    return redirect("login")