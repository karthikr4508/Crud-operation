from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import DETAILS

# Create your views here.

#SIGNUP CODES
def LoginPage(request):
    return render(request,'./login.html')
def SignupPage(request):
    return render(request,'./signup.html')
def InsertDetails(request):
    name=request.POST['a']
    phone=int(request.POST['b'])
    email=request.POST['c']
    userpassword=request.POST['d']
    confirmpassword=request.POST['e']
    #phoneNumber
    phoneFlag=False
    if 6000000000<=phone<=9999999999:
        phoneFlag=True
    #email
    emailFlag=False
    special=0
    upper=0
    for i in email:
        if i.isupper():
            upper+=1
        if i=='@':
            special+=1
    if special>=1 and upper==0:
        emailFlag=True

    #passwords
    passwordFlag=False
    pupper=0
    plower=0
    pdigit=0
    pspecial=0
    for i in userpassword:
        if i.isupper():
            pupper+=1
        elif i.islower():
            plower+=1
        elif '0'<=i<='9':
            pdigit+=1
        else:
            pspecial+=1
    if len(userpassword)>=3 and pupper>=1 and plower>=1 and pdigit>=1 and pspecial>=1:
        passwordFlag=True
    
    #confirmpassword
    confirmFlag=False
    if userpassword==confirmpassword:
        confirmFlag=True
    
    #conclusion
    if phoneFlag==True and emailFlag==True and passwordFlag==True and confirmFlag==True:
        obj=DETAILS()
        obj.Name=name
        obj.Phone=phone
        obj.Email=email
        obj.Password=userpassword
        obj.save()
        return render(request,'./final.html',context={'name':name})
    else:
        return render(request,'./signup.html',context={'error':'Invalid User Details'})
def EndPage(request):
    return render(request,'./final.html')
def AgainLogin(request):
    return redirect('salam')
def PasswordRecheck(request):
    return render(request,'./forgot.html')

#FORGOT PASSWORD CODES
def ReceivePhoneNumber(request):
    Recheck=int(request.POST['got'])
    if 6000000000<=Recheck<=9999999999:
        try:
            obj=DETAILS.objects.get(Phone=Recheck)
            return render(request,'./forgotpassword.html',context={'id':obj.id})
        except:
            return HttpResponse('Number is not here')
    else:
        return render(request,'./forgot.html',context={'error':'Check the Number'})
def PasswordChanged(request,id):
    modifiedpassword=request.POST['forgotpassword']
    modifiedconfirmpassword=request.POST['confirmation']
    obj=DETAILS.objects.get(id=id)
    obj.Password=modifiedpassword
    obj.save()
    return render(request,'./thelastpage.html')

#LOGIN PAGE CODES
def FrontPage(request):
    loginusername=request.POST['loginname']
    loginpassword=request.POST['loginpassword']
    try:
        obj=DETAILS.objects.get(Email=loginusername)
        if obj.Password==loginpassword:
            return render(request,'./homepage.html')
        else:
            return render(request,'./login.html',context={'error':"password incorrect"})
    except:
        return render(request,'./login.html',context={'error':"invalid user"})



    



