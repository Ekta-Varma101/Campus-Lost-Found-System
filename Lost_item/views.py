from django.shortcuts import render,redirect
from Lost_item.models import Lost_items
from .form import Lost_Items


def alllost_items(request):
    data=Lost_items.objects.all()
    context={
        "data":data,
    }
    return render(request,"lost_items/alllost_items.html",context)

def addlost_items(request):
    if(request.method=="POST"):
        myform=Lost_Items(request.POST,request.FILES)
        myform.user_id=request.user
        context={
            "myform":myform
        }

        if(myform.is_valid()):
            item=myform.save(commit=False)
            print(myform.cleaned_data['image'])
            item.user_id=request.user
            item.save()
            return redirect("alllost_items")
    else:
        myform=Lost_Items()
        context={
            "myform":myform
        }
    return render(request,"lost_items/addlost_items.html",context)

def updatelost_items(request,id):
    data=Lost_items.objects.get(id=id)
    if(data.user_id==request.user):
        
        if(request.method=="POST"):
            myform=Lost_Items(request.POST,instance=data)
            context={
                "myform":myform
            }

            if(myform.is_valid()):
                myform.save()
                return redirect("alllost_items")
        else:
            myform=Lost_Items(instance=data)
            context={
                "myform":myform
            }
    else:
        context={
            "Error":"You Can't Update someones else's items"
        }
    return render(request,"lost_items/updatelost_items.html",context)

def deletelost_items(request,id):
    context={}
    data=Lost_items.objects.get(id=id)
    if(data.user_id==request.user):
        data.delete()
        return redirect("alllost_items")
    else:
        context={
            "Error":"You Can't Delete someone else's data"
        }
    return render(request,"lost_items/deletelost_items.html",context)
    




