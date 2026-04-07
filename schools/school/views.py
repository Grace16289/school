from django.shortcuts import render,redirect
from.forms import SchoolForm
from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger
from .models import School


def addrecords(request):
    form=SchoolForm()
    if request.method=="POST":
        form=SchoolForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
        else:
            print(form.errors)
            #form=SchoolForm()
    return render(request,'school/add.html',{'form':form})




def displayrecords(request):
    allrecords=School.objects.all()
    paginator=Paginator(allrecords,3)
    page=request.GET.get('page')
    try:
        posts=paginator.page(page)

    except PageNotAnInteger:
        posts=paginator.page(1)

    except EmptyPage:
        posts=paginator.page(paginator.num_pages)
    return render(request, 'school/display.html',{'page':page,'posts':posts})

def index(request):
    return render(request,'school/index.html')


