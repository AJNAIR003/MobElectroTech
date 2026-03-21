from django.shortcuts  import render,redirect
from User.models import *
from Guest.models import *
from Admin.models import *
from Seller.models import *
from django.db.models import Sum
from django.utils import timezone
from datetime import date
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse

# Create your views here.
def Profile(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        return render(request,"User/Profile.html",{'data':userdata})
def EditProfile(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        if request.method=="POST":
            name=request.POST.get("txt_name")
            email=request.POST.get("txt_email")
            contact=request.POST.get("txt_contact")
            address=request.POST.get("txt_address")
            userdata.user_name=name
            userdata.user_email=email
            userdata.user_contat=contact
            userdata.user_address=address
            userdata.save()
            return render(request,"User/Profile.html",{'msg':"Updated"})
        else:
            return render(request,"User/Editprofile.html",{'data':userdata})
def ChangePassword(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        dbpass=userdata.user_password
        if request.method=="POST":
            old=request.POST.get("txt_old")
            new=request.POST.get("txt_new")
            confirm=request.POST.get("txt_re")
            if old == dbpass:
                if new == confirm:
                    userdata.user_password=new
                    userdata.save()
                    return render(request,"User/Profile.html",{'msg':"Updated"})
                else:
                    return render(request,"User/Profile.html",{'msg':"NotEquel"})
            else:
                return render(request,"User/Profile.html",{'msg':'DoesNotMatch'})
        else:
            return render(request,"User/Changepassword.html",{'data':userdata})

def Homepage(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        return render(request,"User/Homepage.html",{'data':userdata})

def Complaint(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        complaintdata=tbl_complaint.objects.filter(userid=request.session['uid'])
        if request.method=="POST":
            title=request.POST.get("txt_title")
            content=request.POST.get("txt_content")
            tbl_complaint.objects.create(complaint_title=title,complaint_content=content,userid=userdata)
            return render(request,"User/Complaint.html",{'msg':'Reg success'})
        else:
            return render(request,"User/Complaint.html",{'data':userdata,'complaintdata':complaintdata})
def sellerComplaint(request,sid):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.get(id=request.session['uid'])
        complaintdata=tbl_complaint.objects.filter(userid=request.session['uid'],sellerid=sid)
        sellerdata=tbl_seller.objects.get(id=sid)
        if request.method=="POST":
            title=request.POST.get("txt_title")
            content=request.POST.get("txt_content")
            tbl_complaint.objects.create(complaint_title=title,complaint_content=content,userid=userdata,sellerid=sellerdata)
            return render(request,"User/Complaint.html",{'msg':'cOMPLAINT REGISTERED'})
        else:
            return render(request,"User/Complaint.html",{'data':userdata,'complaintdata':complaintdata})
def delcomplaint(request,dcid):
    tbl_complaint.objects.get(id=dcid).delete()
    return redirect("User:Complaint")

def viewproduct(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        categorydata=tbl_category.objects.all()
        subcategorydata=tbl_subcategory.objects.all()
        branddata=tbl_brand.objects.all()
        modeldata=tbl_model.objects.all()
        productdata=tbl_product.objects.all()
        if request.method=="POST":
            subcatid=request.POST.get("sel_subcategory")
            modelid=request.POST.get("sel_model")
            productdata=tbl_product.objects.filter(subcategory_id=subcatid,model_id=modelid)
        return render(request,"User/Viewproduct.html",{'productdata':productdata,'categorydata':categorydata,'subcategorydata':subcategorydata,'branddata':branddata,'modeldata':modeldata})

def Ajaxsubcat(request):
    catid=request.GET.get('catid')
    SubCatData=tbl_subcategory.objects.filter(category=catid)
    return render(request,"Seller/Ajaxsubcat.html",{'SubCatData':SubCatData})
def Ajaxmodel(request):
    modelid=request.GET.get('modelid')
    ModelData=tbl_model.objects.filter(brand=modelid)
    return render(request,"Seller/Ajaxmodel.html",{'ModelData':ModelData})

def viewmore(request,pid):
    productdata=tbl_product.objects.get(id=pid)
    total_stock = tbl_stock.objects.filter(
        product=productdata
    ).aggregate(total=Sum('stock_count'))['total'] or 0

    total_cart = tbl_cart.objects.filter(
        product=productdata,
        cart_status=1
    ).aggregate(total=Sum('cart_quantity'))['total'] or 0

    available = total_stock - total_cart
    gallerydata=tbl_gallery.objects.filter(product=pid)
    data=tbl_user.objects.get(id=request.session['uid'])
    email=data.user_email
    send_mail(
            'Respected Sir/Madam ',#subject
            "\rYour Product has been Successfuly Added to Cart "    
            "\r By"
            "\r MobElectro Tech" ,#body
            settings.EMAIL_HOST_USER,
            [email],
            )
    return render(request,"User/Viewmore.html",{'productdata':productdata,'gallerydata':gallerydata,'available': available,})

def addtocart(request,ptid):
    userdata=tbl_user.objects.get(id=request.session['uid'])
    productdata=tbl_product.objects.get(id=ptid)
    bookingcount=tbl_booking.objects.filter(userid=request.session['uid'],booking_status=0).count()

    if bookingcount > 0:
        bookingdata=tbl_booking.objects.get(userid=userdata,booking_status=0)
        cartcount=tbl_cart.objects.filter(booking=bookingdata,product=productdata,cart_status=0).count()
        if cartcount > 0:
            return render(request,"User/Viewproduct.html",{'msg':'Already in cart'})
        else:
            tbl_cart.objects.create(booking=bookingdata,product=productdata)
            return render(request,"User/Viewproduct.html",{'msg':'Added to cart'})
    else:
        newbooking=tbl_booking.objects.create(userid=userdata)
        tbl_cart.objects.create(product=productdata,booking=newbooking)
        return render(request,"User/Viewproduct.html",{'msg':'Added to cart'}) 

def MyCart(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")

    if request.method == "POST":
        bookingdata = tbl_booking.objects.get(id=request.session["bookingid"])
        bookingdata.booking_amount = request.POST.get("carttotalamt")
        bookingdata.booking_status = 1
        bookingdata.save()

        cart = tbl_cart.objects.filter(booking=bookingdata)

        # 🔥 REDUCE STOCK HERE
        for i in cart:
            qty = i.cart_quantity
            stocks = tbl_stock.objects.filter(product=i.product).order_by('stock_date')

            for s in stocks:
                if qty <= 0:
                    break

                if s.stock_count >= qty:
                    s.stock_count -= qty
                    s.save()
                    qty = 0
                else:
                    qty -= s.stock_count
                    s.stock_count = 0
                    s.save()

            i.cart_status = 1
            i.save()

        return redirect("User:payment")

    else:
        bookcount = tbl_booking.objects.filter(
            userid=request.session["uid"],
            booking_status=0
        ).count()

        if bookcount > 0:
            book = tbl_booking.objects.get(
                userid=request.session["uid"],
                booking_status=0
            )
            request.session["bookingid"] = book.id

            cart = tbl_cart.objects.filter(booking=book)

            for i in cart:
                total_stock = tbl_stock.objects.filter(
                    product=i.product
                ).aggregate(total=Sum('stock_count'))['total'] or 0

                total_cart = tbl_cart.objects.filter(
                    product=i.product,
                    cart_status=1
                ).aggregate(total=Sum('cart_quantity'))['total'] or 0

                i.total_stock = max(total_stock - total_cart, 0)

            return render(request, "User/MyCart.html", {'cartdata': cart})

        else:
            return render(request, "User/MyCart.html")
   
def DelCart(request,did):
   tbl_cart.objects.get(id=did).delete()
   return redirect("User:MyCart")

def CartQty(request):
    qty = int(request.GET.get("QTY"))
    cartid = request.GET.get("ALT")

    cart = tbl_cart.objects.get(id=cartid)
    product = cart.product

    total_stock = tbl_stock.objects.filter(
        product=product
    ).aggregate(total=Sum('stock_count'))['total'] or 0

    total_cart = tbl_cart.objects.filter(
        product=product,
        cart_status=1
    ).exclude(id=cartid).aggregate(total=Sum('cart_quantity'))['total'] or 0

    available = total_stock - total_cart

    # 🚨 BLOCK EXCEED
    if qty > available:
        return JsonResponse({
            "status": "error",
            "msg": "Stock limit exceeded",
            "max": available
        })

    cart.cart_quantity = qty
    cart.save()

    return JsonResponse({"status": "success"})

def payment(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        data=tbl_user.objects.get(id=request.session['uid'])
        bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
        amount=bookingdata.booking_amount
        cartdata=tbl_cart.objects.filter(booking=request.session["bookingid"])
        if request.method=="POST":
            bookingdata.booking_status=2
            bookingdata.save()
            for i in cartdata:
                i.cart_status=2
                i.save()
            email=data.user_email
            send_mail(
            'Respected Sir/Madam ',#subject
            "\rYour Payment has Successfully Completed "
            "\r By"
            "\r MobElectro Tech" ,#body
            settings.EMAIL_HOST_USER,
            [email],
            )
            return render(request,"User/Payment.html",{'msg':'Payment Success'}) 
        
        else:
            return render(request,"User/Payment.html",{'amount':amount,'bookingdata':bookingdata})

def Mybooking(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        bookingdata=tbl_booking.objects.filter(userid=request.session["uid"],booking_status__gt=1)
        return render(request,"User/Mybooking.html",{'bookingdata':bookingdata})

def Bookservice(request,pbid):
    productdata=tbl_product.objects.get(id=pbid)
    category=productdata.subcategory.category.id
    seller=productdata.seller.id
    servicedata=tbl_sellerservice.objects.filter(seller=seller,service__category=category)
    if request.method=="POST":
        serviceid=request.POST.get("sel_service")
        userdata=tbl_user.objects.get(id=request.session['uid'])
        sellerservice=tbl_sellerservice.objects.get(id=serviceid)
        product=tbl_product.objects.get(id=pbid)
        tbl_servicebooking.objects.create(userid=userdata,sellerservice=sellerservice,product=product)
        return render(request,"User/Bookservice.html",{'msg':'Service Booked Successfully'})
    else:
        return render(request,"User/Bookservice.html",{'pbid':pbid,'servicedata':servicedata})

def Myservice(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")
    else:
        servicebooking=tbl_servicebooking.objects.filter(userid=request.session["uid"])
        return render(request,"User/Myservice.html",{'servicebooking':servicebooking})

def rating(request,mid):
    parray=[1,2,3,4,5]
    mid=mid
    # wdata=tbl_booking.objects.get(id=mid)
    
    counts=0
    counts=stardata=tbl_rating.objects.filter(product=mid).count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.filter(product=mid).order_by('-rating_datetime')
        for i in stardata:
            res=res+i.rating_value
        avg=res//counts
        # print(avg)
        return render(request,"User/Rating.html",{'mid':mid,'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html",{'mid':mid})
    
def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    
    user_review=request.GET.get('user_review')
    pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user=tbl_user.objects.get(id=request.session['uid']),rating_content=user_review,rating_value=rating_data,product=tbl_product.objects.get(id=pid))
    stardata=tbl_rating.objects.filter(product=pid).order_by('-rating_datetime')
    return render(request,"User/AjaxRating.html",{'data':stardata,'ar':parray})

def starrating(request):
    r_len = 0
    five = four = three = two = one = 0
    # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
    rate = tbl_rating.objects.filter(product=request.GET.get("pdt"))
    ratecount = tbl_rating.objects.filter(product=request.GET.get("pdt")).count()
    for i in rate:
        if int(i.rating_value) == 5:
            five = five + 1
        elif int(i.rating_value) == 4:
            four = four + 1
        elif int(i.rating_value) == 3:
            three = three + 1
        elif int(i.rating_value) == 2:
            two = two + 1
        elif int(i.rating_value) == 1:
            one = one + 1
        else:
            five = four = three = two = one = 0
        # print(i.rating_value)
        # r_len = r_len + int(i.rating_value)
    # rlen = r_len // 5
    # print(rlen)
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)
def externalservice(request):

    if "uid" not in request.session:
        return redirect("Guest:Login")

    seller = tbl_seller.objects.all()
    requests = tbl_externalservice.objects.filter(userid=request.session["uid"])

    if request.method == "POST":
        tbl_externalservice.objects.create(
            product_name=request.POST.get("txt_product"),
            product_brand=request.POST.get("txt_brand"),
            problem_description=request.POST.get("txt_problem"),
            product_image=request.FILES.get("txt_image"),
            sellerid=tbl_seller.objects.get(id=request.POST.get("seller")),
            userid=tbl_user.objects.get(id=request.session["uid"])
        )

        return redirect("User:externalservice")

    return render(
        request,
        "User/ExternalService.html",
        {"seller": seller, "requests": requests}
    )
def myexternalservice(request):
    data=tbl_externalservice.objects.filter(userid=request.session["uid"])
    return render(request,"User/MyExternalService.html",{"data":data})

def extservicepayment(request,id):
    data = tbl_externalservice.objects.get(id=id)

    if request.method == "POST":
        data.service_status = 5   # 5 = Paid
        data.save()

        return render(request,"User/Payment.html",{
            "msg":"Payment Successful"
        })

    return render(request,"User/Payment.html",{
        'data':data
    })

def servicepayment(request,id):

    data = tbl_servicebooking.objects.get(id=id)

    if request.method == "POST":
        data.servicebooking_status = 6
        data.save()

        return redirect("User:Myservice")

    return render(request,"User/Payment.html",{"data":data})
def logout(request):
    del request.session["uid"]
    return redirect("Guest:Login")