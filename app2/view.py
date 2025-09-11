from django.shortcuts import render,redirect
def even(request):
    s=''
    if request.method=='POST':
        a=eval(request.POST.get('num1'))
        if a%2==0:
            s="even number"
        else:
            s="odd number"
    return render(request,'even.html',{'so':s})