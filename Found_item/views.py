from django.shortcuts import render,redirect
from Found_item.models import Found_items
from .form import Found_Items


def allfound_items(request):
    data=Found_items.objects.all()
    context={
        "data":data,
    }
    return render(request,"found_items/allfound_items.html",context)

def addfound_items(request):
    if(request.method=="POST"):
        myform=Found_Items(request.POST,request.FILES)
        myform.user_id=request.user
        context={
            "myform":myform
        }

        if(myform.is_valid()):
            item=myform.save(commit=False)
            print(myform.cleaned_data['image'])
            item.user_id=request.user
            item.save()
            return redirect("allfound_items")
    else:
        myform=Found_Items()
        context={
            "myform":myform
        }
    return render(request,"found_items/addfound_items.html",context)

def updatefound_items(request,id):
    data=Found_items.objects.get(id=id)
    if(data.user_id==request.user):
        
        if(request.method=="POST"):
            myform=Found_Items(request.POST,instance=data)
            context={
                "myform":myform
            }

            if(myform.is_valid()):
                myform.save()
                return redirect("allfound_items")
        else:
            myform=Found_Items(instance=data)
            context={
                "myform":myform
            }
    else:
        context={
            "Error":"You Can't Update someones else's items"
        }
    return render(request,"found_items/updatefound_items.html",context)

def deletefound_items(request,id):
    context={}
    data=Found_items.objects.get(id=id)
    if(data.user_id==request.user):
        data.delete()
        return redirect("allfound_items")
    else:
        context={
            "Error":"You Can't Delete someone else's data"
        }
    return render(request,"found_items/deletefound_items.html",context)
    




