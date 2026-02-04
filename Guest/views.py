from django.shortcuts  import render,redirect
from Guest.models import *
from Admin.models import *
from User.models import *
from Seller.models import *
from django.utils import timezone
from datetime import date
from django.conf import settings
from django.core.mail import send_mail


# Create your views here.
def Newuser(request):
    # userdata=tbl_user.objects.all()
    districtdata=tbl_district.objects.all()
    
    if request.method=="POST":
        user_name=request.POST.get("txt_name")
        user_gender=request.POST.get("gender")
        user_contact=request.POST.get("txt_contact")
        user_email=request.POST.get("txt_email")
        user_password=request.POST.get("txt_pass")
        place=tbl_place.objects.get(id=request.POST.get("place"))
        user_address=request.POST.get("txt_address")
        user_file=request.FILES.get("txt_file")
        usercount=tbl_user.objects.filter(user_email=user_email).count()
        if usercount>0:
            return render(request,"Guest/Newuser.html",{'msg':"Email already exist"})
        else:
            data=tbl_user.objects.create(user_name=user_name,user_gender=user_gender,user_contact=user_contact,user_email=user_email,user_password=user_password,place=place,user_address=user_address,user_file=user_file)
                  
            email=data.user_email
            send_mail(
            'Respected Sir/Madam ',#subject
            "\rYour request was Registered "
            "\r1, Please Wait for the confirmation "
            "\r By"
            "\r MobElectro Tech" ,#body
            settings.EMAIL_HOST_USER,
            [email],
            )
        return render(request,"Guest/Newuser.html",{'msg':"Data Inserted"})
    else:
        return render(request,"Guest/Newuser.html",{'districtdata':districtdata})

def AjaxPlace(request):
    districtid=request.GET.get('did')
    PlaceData=tbl_place.objects.filter(district=districtid)
    return render(request,"Guest/AjaxPlace.html",{'PlaceData': PlaceData})

def Login(request):
    if request.method=="POST":
        email=request.POST.get("txt_email")
        password=request.POST.get("txt_password")
        usercount=tbl_user.objects.filter(user_email=email,user_password=password,user_status=1).count()
        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        sellercount=tbl_seller.objects.filter(seller_email=email,seller_password=password,seller_status=1 ).count()
        

        if usercount > 0 :
            userdata=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userdata.id
            return redirect("User:Homepage")
        elif admincount > 0 :
            admindata=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admindata.id
            return redirect("Admin:Homepage")
        elif sellercount > 0 :
            sellerdata=tbl_seller.objects.get(seller_email=email,seller_password=password)
            request.session['sid']=sellerdata.id
            return redirect("Seller:Homepage")
        else:
            return render (request,"Guest/Login.html",{'msg':'Invalid Login'})
    else:
        return render(request,"Guest/Login.html")

def Newseller(request):
    districtdata=tbl_district.objects.all()
    if request.method=="POST":
        seller_name=request.POST.get("txt_name")
        seller_contact=request.POST.get("txt_contact")
        seller_email=request.POST.get("txt_email")
        seller_password=request.POST.get("txt_pass")
        seller_confirmpass=request.POST.get("txt_confpass")
        place=tbl_place.objects.get(id=request.POST.get("place"))
        seller_date=request.POST.get("txt_date")
        seller_lisencenum=request.POST.get("txt_lisence")
        seller_ownername=request.POST.get("txt_ownername")
        seller_lisenceproof=request.FILES.get("file_lisenceproof")
        seller_adharcard=request.FILES.get("file_adharcard")
        sellercount=tbl_seller.objects.filter(seller_email=seller_email).count()
        if sellercount>0:
            return render(request,"Guest/Newseller.html",{'msg':"Email already exist"})
        else:
            data=tbl_seller.objects.create(seller_name=seller_name,seller_contact=seller_contact,seller_email=seller_email,seller_password=seller_password,place=place,seller_date=seller_date,seller_lisencenum=seller_lisencenum,seller_ownername=seller_ownername,seller_lisence=seller_lisenceproof,seller_adharcard=seller_adharcard)
            email=data.seller_email
            send_mail(
            'Respected Sir/Madam ',#subject
            "\rYour request was Registered "
            "\r1, Please Wait for the confirmation "
            "\r By"
            "\r MobElectro Tech" ,#body
            settings.EMAIL_HOST_USER,
            [email],
            )
        return render(request,"Guest/Newseller.html",{'msg':"Data Inserted"})
    else:
        return render(request,"Guest/Newseller.html",{'districtdata':districtdata})

def indexpage(request):
    return render(request,"Guest/index.html")
