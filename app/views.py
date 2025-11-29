from django.shortcuts import render  ,redirect
from django.urls import reverse
from urllib .parse import urlencode
from .models import *

# Create your views here.
def landingpage(req):
    return render(req,'landing.html')


def register(req):
    return render (req ,'register.html')


def data(req):
    if req.method == 'POST':
        n = req.POST.get('name')
        e = req.POST.get('email')
        c = req.POST.get('contact')
        d= req.POST.get('details')
        g = req.POST.get('gender')
        q = req.POST.get('qualification')
        ed = req.POST.get('education')
        i= req.FILES.get('profile_pic')
        doc= req.FILES.get('document')
        v= req.FILES.get('video')
        a= req.FILES.get('audio')
        p= req.POST.get('pass')
        cp = req.POST.get('cpass')

        user = Student.objects.filter(email=e)

        if user:
            msg = 'alredy exixt'
            return render(req , 'register.html' ,{'msg':msg})
        else:
           if p == cp:
             Student.objects.create(name = n ,email =e ,contact=c ,details=d ,gender=g ,qualification= q ,education=ed ,profile_pic = i,
                               document= doc,video=v ,audio = a ,passw = p)
             return render(req , 'login.html' ,{'y':'reg done'})
           else:
               pmsg = 'pass and cpass not match'

               #from phle se fill hua ayega  get kne ke liye form pe value nam ka attribute use hoga value ={{data.name}}
               data ={'name':n ,'email' :e ,'contact' :c ,'details':d ,'gender':g ,'qualification':q ,'education':ed ,"profile_pic" : i,
                               'document':doc,'video':v ,'audio' : a ,}
               return render(req , 'register.html' ,{'pmsg':pmsg ,'data':data} )
        

def login(req):
    return render(req ,'login.html')


def logindata (req):
    if req.method == 'POST':
        le = req.POST.get('lemail')
        lp = req.POST.get('lpass')
        user = Student.objects.filter(email=le)

        if user:
            userdata=Student.objects.get(email=le)
            name = userdata.name
            storepass = userdata.passw
            image = userdata.profile_pic
            email = userdata.email
            print(name ,storepass,image ,email)

           
            if lp == storepass:
                data ={'name':name ,'email':email ,'pass':storepass ,'image':image }
                baseurl=reverse('dashboard')
                data = urlencode(data)
                url = f'{baseurl}?{data}'
                return redirect(url)
                # return render(req,'dashboard.html',data )

            else:
             msg='pass and email not match'
            return render(req,'login.html' ,{'msg':msg ,'email':le})


    else:
     msg ="email id not register"    
    return render(req,'register.html' ,{'msg':msg})


def dashboard(req):
    print(req.GET)
    print('hrr')
    e=req.GET.get('email')
    p=req.GET.get('pass')
    print(e,p)
    if e and p:
        n=req.GET.get('name')
        e=req.GET.get('email')
        p=req.GET.get('pass')
        i=req.GET.get('image')


        
        print(n,e,p ,i)
        data={'name':n,'email':e,'pass':p ,'image':i}
        return render(req,'dashboard.html',{'data':data})
    else:
        # return render(req,'login.html')
        #for url
        baseurl=reverse('login')
        
        return redirect(baseurl)