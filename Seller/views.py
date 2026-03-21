from django.shortcuts import render,redirect
from User.models import *
from Guest.models import *
from Admin.models import *
from Seller.models import *
from django.db.models import Sum

def Homepage(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        sellerdata=tbl_seller.objects.get(id=request.session['sid'])
        return render(request,"Seller/Homepage.html",{'data':sellerdata})

def Profile(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        sellerdata=tbl_seller.objects.get(id=request.session['sid'])
        return render(request,"Seller/Profile.html",{'data':sellerdata})

def ChangePassword(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        profiledata=tbl_seller.objects.get(id=request.session['sid'])
        dbpass=profiledata.seller_password
        if request.method=="POST":
            old=request.POST.get('txt_old')
            new=request.POST.get('txt_new')
            confirm=request.POST.get('txt_re')
            if old==dbpass:
                if new==confirm:
                    profiledata.seller_password=new
                    profiledata.save()
                    return render(request,"Seller/Profile.html",{'msg':'Updated'})
                else:
                    return render(request,"Seller/EditProfile.html",{'msg':'Updated'})
            else:
                return render(request,"Seller/EditProfile.html",{'Data':profiledata})
        return render(request,"Seller/Changepassword.html")


def EditProfile(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        profiledata=tbl_seller.objects.get(id=request.session['sid'])
        if request.method=="POST":
            name=request.POST.get('txt_name')
            email=request.POST.get('txt_email')
            contact=request.POST.get('txt_contact')
            date=request.POST.get('txt_date')
            lisencenum=request.POST.get('txt_lno')
            ownername=request.POST.get('txt_on')
            profiledata.seller_name=name
            profiledata.seller_email=email
            profiledata.seller_contact=contact
            profiledata.seller_date=date
            profiledata.seller_lisencenum=lisencenum
            profiledata.seller_ownername=ownername
            profiledata.save()
            return render(request,"Seller/EditProfile.html",{'msg':'Updated'})
        else:
            return render(request,"Seller/EditProfile.html",{'Data':profiledata})

def AjaxSubCat(request):
    catid=request.GET.get('catid')
    SubCatData=tbl_subcategory.objects.filter(category=catid)
    return render(request,"Seller/Ajaxsubcat.html",{'SubCatData':SubCatData})
def AjaxModel(request):
    modelid=request.GET.get('modelid')
    ModelData=tbl_model.objects.filter(brand=modelid)
    return render(request,"Seller/Ajaxmodel.html",{'ModelData':ModelData})


def Product(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        sellerdata = tbl_seller.objects.get(id=request.session['sid'])
        categorydata = tbl_category.objects.all()
        subcategorydata = tbl_subcategory.objects.all()
        branddata = tbl_brand.objects.all()
        modeldata = tbl_model.objects.all()

        productdata = tbl_product.objects.filter(seller_id=request.session['sid'])

        for i in productdata:
            total_stock = tbl_stock.objects.filter(product=i).aggregate(total=Sum('stock_count'))['total'] or 0

            total_cart = tbl_cart.objects.filter(product=i, cart_status=1).aggregate(total=Sum('cart_quantity'))['total'] or 0

            i.available = max(total_stock - total_cart, 0)

        if request.method == "POST":
            pname = request.POST.get('name')
            pdetails = request.POST.get('details')
            pprice = request.POST.get('price')
            pphoto = request.FILES['photo']
            psubcat = tbl_subcategory.objects.get(id=request.POST.get('sel_subcategory'))
            pmodel = tbl_model.objects.get(id=request.POST.get('sel_model'))
            sellerid = request.session['sid']

            tbl_product.objects.create(
                product_name=pname,
                product_details=pdetails,
                product_price=pprice,
                product_photo=pphoto,
                subcategory=psubcat,
                model=pmodel,
                seller_id=sellerid
            )

            return render(request, "Seller/Product.html", {
                'msg': 'Added',
                'categorydata': categorydata,
                'subcategorydata': subcategorydata,
                'branddata': branddata,
                'modeldata': modeldata,
                'sellerdata': sellerdata,
                'productdata': productdata
            })

        else:
            return render(request, "Seller/Product.html", {
                'categorydata': categorydata,
                'subcategorydata': subcategorydata,
                'branddata': branddata,
                'modeldata': modeldata,
                'sellerdata': sellerdata,
                'productdata': productdata
            })

def DeleteProduct(request,pid):
    productdata=tbl_product.objects.get(id=pid)
    productdata.delete()
    return Product(request)
def Addgallery(request,gid):
    productdata=tbl_product.objects.get(id=gid)
    gallerydata=tbl_gallery.objects.filter(product=gid)
    if request.method=="POST":
        gphoto=request.FILES['file_photo']
        productid=tbl_product.objects.get(id=gid)
        tbl_gallery.objects.create(gallery_photo=gphoto,product=productid)
        return render(request,"Seller/Gallery.html",{'msg':'Added','gid':gid})
    else:
        return render(request,"Seller/Gallery.html",{'productdata':productdata,'gallerydata':gallerydata,'gid':gid})
    
def Deletegallery(request,dgid):
    gallerydata=tbl_gallery.objects.get(id=dgid)
    gallerydata.delete()
    return redirect("Seller:Addgallery",gid=gallerydata.product.id)

def Addstock(request, sid):
    productdata = tbl_product.objects.get(id=sid)
    stockdata = tbl_stock.objects.filter(product=productdata)

    if request.method == "POST":
        stock_count = request.POST.get('stock_count')

        tbl_stock.objects.create(
            stock_count=stock_count,
            product=productdata
        )

        return render(request,"Seller/Stock.html",
        {'msg':'Added','sid':sid,'productdata':productdata,'stockdata':stockdata})

    else:
        return render(request,"Seller/Stock.html",
        {'productdata':productdata,'stockdata':stockdata,'sid':sid})

def Deletestock(request,dsid):
    stockdata=tbl_stock.objects.get(id=dsid)
    stockdata.delete()
    return redirect("Seller:Addstock",sid=stockdata.product.id)

def myservices(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        sellerdata=tbl_seller.objects.get(id=request.session['sid'])
        categorydata=tbl_category.objects.all()
        servicedata=tbl_service.objects.all()
        sellerservicedata=tbl_sellerservice.objects.filter(seller_id=request.session['sid'])
        if request.method=="POST":
            amount=request.POST.get('txt_amount')
            serviceid=request.POST.get('sel_service')
            sellerid=request.session['sid']
            tbl_sellerservice.objects.create(sellerservice_amount=amount,service_id=request.POST.get('sel_service'),seller_id=sellerid)
            return render(request,"Seller/Myservice.html",{'msg':'Added'})
        else:
            return render(request,"Seller/Myservice.html",{'data':sellerdata,'servicedata':servicedata,'categorydata':categorydata,'sellerservicedata':sellerservicedata})


def Ajaxservice(request):
    serviceid=request.GET.get('serviceid')
    servicedata=tbl_service.objects.filter(category=serviceid)
    return render(request,"Seller/Ajaxservice.html",{'servicedata':servicedata})

def deleteservice(request,dsid):
    sellerservicedata=tbl_sellerservice.objects.get(id=dsid)
    sellerservicedata.delete()
    return myservices(request)

def viewbooking(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        bookingdata=tbl_booking.objects.filter(tbl_cart__product__seller=request.session["sid"],booking_status__gt=1)
        return render(request,"Seller/Viewbooking.html",{'bookingdata':bookingdata})

def Pack(request,bid):
    cartdata=tbl_cart.objects.get(id=bid)
    cartdata.cart_status=3
    cartdata.save()
    return viewbooking(request)

def Ship(request,sid):
    cartdata=tbl_cart.objects.get(id=sid)
    cartdata.cart_status=4
    cartdata.save()
    return viewbooking(request)

def outfordelivery(request,oid):
    cartdata=tbl_cart.objects.get(id=oid)
    cartdata.cart_status=5
    cartdata.save()
    return viewbooking(request)

def Delivery(request,did):
    cartdata=tbl_cart.objects.get(id=did)
    cartdata.cart_status=6  
    cartdata.save()
    return viewbooking(request)

def servicebooking(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        servicebookingdata=tbl_servicebooking.objects.filter(sellerservice__seller=request.session["sid"])
        return render(request,"Seller/Servicesbooked.html",{'servicebookingdata':servicebookingdata})

def ServiceBookingAccept(request,sid):
    servicebookingdata=tbl_servicebooking.objects.get(id=sid)
    servicebookingdata.servicebooking_status=2
    servicebookingdata.save()
    return render (request,"Seller/Servicesbooked.html",{'msg':'Accepted'})

def ServiceBookingReject(request,sid):
    servicebookingdata=tbl_servicebooking.objects.get(id=sid)
    servicebookingdata.servicebooking_status=3
    servicebookingdata.save()
    return render(request,"Seller/Servicesbooked.html",{'msg':'Rejected'})

def ServiceBookingStart(request,sid):
    servicebookingdata=tbl_servicebooking.objects.get(id=sid)
    servicebookingdata.servicebooking_status=4
    servicebookingdata.save()
    return render (request,"Seller/Servicesbooked.html",{'msg':'Started'})

def ServiceBookingCompleted(request,sid):
    servicebookingdata=tbl_servicebooking.objects.get(id=sid)
    if request.method=="POST":
        amount=request.POST.get('txt_amount')
        servicebookingdata.servicebooking_amount=amount
        servicebookingdata.servicebooking_status=5
        servicebookingdata.save()
        return render (request,"Seller/Servicesbooked.html",{'msg':'Completed'})
    else:
        return render(request,"Seller/ServiceBookingCompleted.html",{'data':servicebookingdata})

def sellerrating(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")

    seller = tbl_seller.objects.get(id=request.session["sid"])

    parray = [1,2,3,4,5]

    # Get all seller products
    products = tbl_product.objects.filter(seller=seller)

    # Get ratings for those products
    stardata = tbl_rating.objects.filter(product__in=products).order_by('-rating_datetime')

    counts = stardata.count()

    if counts > 0:
        res = 0
        for i in stardata:
            res = res + i.rating_value

        avg = res // counts

        return render(request, "Seller/SellerRating.html", {
            'data': stardata,
            'ar': parray,
            'avg': avg,
            'count': counts
        })

    else:
        return render(request, "Seller/SellerRating.html")

def ServiceReport(request):
    seller_id = request.session["sid"]

    from_date = request.GET.get("from_date")
    to_date = request.GET.get("to_date")

    bookings = None
    total = pending = accepted = completed = cancelled  = 0
    total_amount = 0

    if from_date and to_date:
        bookings = tbl_servicebooking.objects.filter(
            sellerservice__seller_id=seller_id,
            servicebooking_date__range=[from_date, to_date]
        )

        total = bookings.count()
        pending = bookings.filter(servicebooking_status=4).count()
        accepted = bookings.filter(servicebooking_status=2).count()
        completed_bookings = bookings.filter(servicebooking_status=5)
        completed = completed_bookings.count()
        cancelled = bookings.filter(servicebooking_status=3).count()

        for booking in completed_bookings:
            if booking.servicebooking_amount:
                try:
                    total_amount += float(booking.servicebooking_amount)
                except ValueError:
                    pass   # skip invalid values

    context = {
        "total": total,
        "pending": pending,
        "accepted": accepted,
        "completed": completed,
        "cancelled": cancelled,
        "total_amount": total_amount,
        "from_date": from_date,
        "to_date": to_date
    }

    return render(request, "Seller/ServiceReport.html", context)

def sellerBookingReport(request):

    if "sid" not in request.session:
        return redirect("Guest:Login")

    seller_id = request.session["sid"]
    from_date = request.GET.get("from_date")
    to_date = request.GET.get("to_date")

    total_bookings = 0
    total_delivered = 0
    total_amount = 0
    show_report = False   # 🔥 important

    if from_date and to_date:
        show_report = True

        bookings = tbl_booking.objects.filter(
            tbl_cart__product__seller=seller_id,
            booking_date__range=[from_date, to_date]
        ).distinct()

        total_bookings = bookings.count()

        delivered = bookings.filter(booking_status__gt=1)
        total_delivered = delivered.count()

        for booking in delivered:
            if booking.booking_amount:
                try:
                    total_amount += float(booking.booking_amount)
                except:
                    pass

    context = {
        "total_bookings": total_bookings,
        "total_delivered": total_delivered,
        "total_amount": total_amount,
        "from_date": from_date,
        "to_date": to_date,
        "show_report": show_report
    }

    return render(request, "Seller/SellerBookingReport.html", context)

def externalservicerequests(request):
    if "sid" not in request.session:
        return redirect("Guest:Login")
    else:
        requests = tbl_externalservice.objects.filter(sellerid=request.session["sid"])
        return render(request,"Seller/ExternalServiceRequests.html",{"requests":requests})

def acceptexternalservice(request,id):
    data=tbl_externalservice.objects.get(id=id)
    data.service_status=1
    data.save()
    return redirect("Seller:externalservicerequests")

def processingexternalservice(request,id):
    data=tbl_externalservice.objects.get(id=id)
    data.service_status=3
    data.save()
    return redirect("Seller:externalservicerequests")
    
def completeexternalservice(request,id):
    data = tbl_externalservice.objects.get(id=id)

    if request.method == "POST":
        data.service_amount = request.POST.get("amount")
        data.service_status = 4
        data.save()

    return redirect("Seller:externalservicerequests")

def rejectexternalservice(request,id):
    data=tbl_externalservice.objects.get(id=id)
    data.service_status=2
    data.save()
    return redirect("Seller:externalservicerequests")

def deliverexternalservice(request,id):
    data = tbl_externalservice.objects.get(id=id)
    data.service_status = 6
    data.save()
    return redirect("Seller:externalservicerequests")

def logout(request):
    del request.session["sid"]
    return redirect("Guest:Login")

def completedelivery(request,id):
    data = tbl_servicebooking.objects.get(id=id)
    data.servicebooking_status = 7
    data.save()
    return redirect("Seller:servicebooking")