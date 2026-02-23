from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
from django.utils import timezone
from datetime import date
from django.conf import settings
from django.core.mail import send_mail
from django.db.models import Count
import json

# Create your views here.
def District(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        districtdata=tbl_district.objects.all()
        if request.method=="POST":
            district=request.POST.get("txt_name")
            districtcount=tbl_district.objects.filter(district_name=district).count()
            if districtcount>0:
                return render(request,"Admin/District.html",{'msg':"District already exist"})
            else:
                tbl_district.objects.create(district_name=district)
                return render(request,"Admin/District.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/District.html",{'districtdata':districtdata})
def Category(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        categorydata=tbl_category.objects.all()
        if request.method=="POST":
            category=request.POST.get("txt_cat")
            categorycount=tbl_category.objects.filter(category_name=category).count()
            if categorycount>0:
                return render(request,"Admin/Category.html",{'msg':"Category already exist"})
            else:
                tbl_category.objects.create(category_name=category)
                return render(request,"Admin/Category.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Category.html",{'categorydata':categorydata})
def Adminreg(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        admindata=tbl_admin.objects.all()
        if request.method=="POST":
            admin_name=request.POST.get("txt_name")
            admin_email=request.POST.get("txt_email")
            admin_password=request.POST.get("txt_password")
            admincount=tbl_admin.objects.filter(admin_email=admin_email).count()
            if admincount>0:
                return render(request,"Admin/Adminreg.html",{'msg':"Email already exist"})
            else:
                tbl_admin.objects.create(admin_name=admin_name,admin_email=admin_email, admin_password= admin_password)
                return render(request,"Admin/Adminreg.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Adminreg.html",{'admindata':admindata})
def deldistrict(request,did):
    tbl_district.objects.get(id=did).delete()
    return redirect("Admin:District")
def delcategory(request,cid):
    tbl_category.objects.get(id=cid).delete()
    return redirect("Admin:Category")
def deladmin(request,aid):
    tbl_admin.objects.get(id=aid).delete()
    return redirect("Admin:Adminreg")
def editdistrict(request,edid):
    editdata=tbl_district.objects.get(id=edid)
    if request.method=="POST":
        district=request.POST.get("txt_name")
        editdata.district_name=district
        editdata.save()
        return redirect("Admin:District")
    else:
        return render(request,"Admin/District.html",{'editdata':editdata})
def editcategory(request,ecid):
    editdata=tbl_category.objects.get(id=ecid)
    if request.method=="POST":
        category=request.POST.get("txt_cat")
        editdata.category_name=category
        editdata.save()
        return redirect("Admin:Category")
    else:
        return render(request,"Admin/Category.html",{'editdata':editdata})
def editadmin(request,eaid):
    editdata=tbl_admin.objects.get(id=eaid)
    if request.method=="POST":
        admin_name=request.POST.get("txt_name")
        admin_email=request.POST.get("txt_email")
        admin_password=request.POST.get("txt_password")
        editdata.admin_name=admin_name
        editdata.admin_email=admin_email
        editdata.admin_password=admin_password
        editdata.save()
        return redirect("Admin:Adminreg")
    else:
        return render(request,"Admin/Adminreg.html",{'editdata':editdata})
def Place(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        districtdata=tbl_district.objects.all()
        placedata=tbl_place.objects.all()
        if request.method=="POST":
                district=tbl_district.objects.get(id=request.POST.get("district"))
                place=request.POST.get("txt_place")
                placecount=tbl_place.objects.filter(place_name=place).count()
                if placecount>0:
                    return render(request,"Admin/Place.html",{'msg':"Place already exist"})
                else:
                    tbl_place.objects.create(place_name=place,district=district)
                return render(request,"Admin/Place.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Place.html",{'districtdata':districtdata,'placedata':placedata})
def editplace(request,epid):
    districtdata=tbl_district.objects.all()
    editdata=tbl_place.objects.get(id=epid)
    if request.method=="POST":
        place_name=request.POST.get("txt_place")
        district=tbl_district.objects.get(id=request.POST.get("district"))
        editdata.place_name=place_name
        editdata.district=district

        editdata.save()
        return redirect("Admin:Place")
    else:
        return render(request,"Admin/Place.html",{'editdata':editdata,'districtdata':districtdata})

def delplace(request,dpid):
    tbl_place.objects.get(id=dpid).delete()
    return redirect("Admin:Place")


def Subcategory(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        categorydata=tbl_category.objects.all()
        subcategorydata=tbl_subcategory.objects.all()
        if request.method=="POST":
                category=tbl_category.objects.get(id=request.POST.get("category"))
                subcategory=request.POST.get("txt_subcat")
                subcatcount=tbl_subcategory.objects.filter(subcat_name=subcategory).count()
                if subcatcount>0:
                    return render(request,"Admin/Subcategory.html",{'msg':"Subcategory already exist"})
                else:
                    tbl_subcategory.objects.create(subcat_name=subcategory,category=category)
                return render(request,"Admin/Subcategory.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Subcategory.html",{'categorydata':categorydata,'subcategorydata':subcategorydata})

def editsubcat(request,escid):
    categorydata=tbl_category.objects.all()
    editdata=tbl_subcategory.objects.get(id=escid)
    if request.method=="POST":
        subcat_name=request.POST.get("txt_subcat")
        category=tbl_category.objects.get(id=request.POST.get("category"))
        editdata.subcat_name=subcat_name
        editdata.category=category

        editdata.save()
        return redirect("Admin:Subcategory")
    else:
        return render(request,"Admin/Subcategory.html",{'editdata':editdata,'categorydata':categorydata})

def delsubcat(request,dscid):
    tbl_subcategory.objects.get(id=dscid).delete()
    return redirect("Admin:Subcategory")

def Department(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        deptdata=tbl_department.objects.all()
        if request.method=="POST":
            department=request.POST.get("txt_dept")
            tbl_department.objects.create(dept_name=department)
            return render(request,"Admin/Department.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Department.html",{'deptdata':deptdata})

def editdept(request,edid):
    editdata=tbl_department.objects.get(id=edid)
    if request.method=="POST":
        department=request.POST.get("txt_dept")
        editdata.dept_name=department
        editdata.save()
        return redirect("Admin:Department")
    else:
        return render(request,"Admin/Department.html",{'editdata':editdata})

def deldept(request,edid):
    tbl_department.objects.get(id=edid).delete()
    return redirect("Admin:Department")

def Designation(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        desigdata=tbl_designation.objects.all()
        if request.method=="POST":
            designation=request.POST.get("txt_desig")
            desigcount=tbl_designation.objects.filter(desig_name=designation).count()
            if desigcount>0:
                return render(request,"Admin/Designation.html",{'msg':"Designation already exist"})
            else:
                tbl_designation.objects.create(desig_name=designation)
            return render(request,"Admin/Designation.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Designation.html",{'desigdata':desigdata})

def editdesig(request,edesid):
    editdata=tbl_designation.objects.get(id=edesid)
    if request.method=="POST":
        designation=request.POST.get("txt_desig")
        editdata.desig_name=designation
        editdata.save()
        return redirect("Admin:Designation")
    else:
        return render(request,"Admin/Designation.html",{'editdata':editdata})

def deldesig(request,edesid):
    tbl_designation.objects.get(id=edesid).delete()
    return redirect("Admin:Designation")

def Employee(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        employeedata=tbl_employee.objects.all()
        departmentdata=tbl_department.objects.all()
        designationdata=tbl_designation.objects.all()
        if request.method=="POST":
            employee_name=request.POST.get("txt_name")
            employee_gender=request.POST.get("gender")
            employee_contact=request.POST.get("txt_contact")
            employee_doj=request.POST.get("txt_date")
            department=tbl_department.objects.get(id=request.POST.get("department"))
            designation=tbl_designation.objects.get(id=request.POST.get("designation"))
            employee_salary=request.POST.get("txt_salary")
            employeecount=tbl_employee.objects.filter(employee_contact=employee_contact).count()
            if employeecount>0:
                return render(request,"Admin/Employee.html",{'msg':"Employee already exist"})
            else:
                tbl_employee.objects.create(employee_name=employee_name,employee_gender=employee_gender,employee_contact=employee_contact,employee_doj=employee_doj,department=department,designation=designation,employee_salary=employee_salary)
            return render(request,"Admin/Employee.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Employee.html",{'employeedata':employeedata,'departmentdata':departmentdata,'designationdata':designationdata})

def editemployee(request,eeid):
    departmentdata=tbl_department.objects.all()
    designationdata=tbl_designation.objects.all()
    editdata=tbl_employee.objects.get(id=eeid)
    if request.method=="POST":
        employee_name=request.POST.get("txt_name")
        employee_gender=request.POST.get("gender")
        employee_contact=request.POST.get("txt_contact")
        employee_doj=request.POST.get("txt_date")
        department=tbl_department.objects.get(id=request.POST.get("department"))
        designation=tbl_designation.objects.get(id=request.POST.get("designation"))
        employee_salary=request.POST.get("txt_salary")
        editdata.employee_name=employee_name
        editdata.employee_gender=employee_gender
        editdata.employee_contact=employee_contact
        editdata.employee_doj=employee_doj
        editdata.employee_name=employee_name
        editdata.department=department
        editdata.designation=designation
        editdata.employee_salary=employee_salary
        editdata.save()
        return redirect("Admin:Employee")
    else:
        return render(request,"Admin/Employee.html",{'editdata':editdata,'departmentdata':departmentdata,'designationdata':designationdata})

def delemployee(request,deid):
    tbl_employee.objects.get(id=deid).delete()
    return redirect("Admin:Employee")

def userlist(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        userdata=tbl_user.objects.all()
        acuserdata=tbl_user.objects.filter(user_status = 1)
        rjuserdata=tbl_user.objects.filter(user_status = 2)
        districtdata=tbl_district.objects.all()
        placedata=tbl_place.objects.all()
        return render(request,"Admin/userlist.html",{'userdata':userdata,'districtdata':districtdata,'placedata':placedata,'acuserdata':acuserdata,'rjuserdata':rjuserdata})

def sellerlist(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        sellerdata=tbl_seller.objects.all()
        acsellerdata=tbl_seller.objects.filter(seller_status = 1)
        rjsellerdata=tbl_seller.objects.filter(seller_status = 2)
        districtdata=tbl_district.objects.all()
        placedata=tbl_place.objects.all()
        return render(request,"Admin/sellerlist.html",{'sellerdata':sellerdata,'districtdata':districtdata,'placedata':placedata,'acsellerdata':acsellerdata,'rjsellerdata':rjsellerdata   })

def acceptseller(request,aid):
    data=tbl_seller.objects.get(id=aid)
    data.seller_status=1
    data.save()
    email=data.seller_email
    send_mail(
        'Respected Sir/Madam ',#subject
        "\rYour request was Accepted becacuse of"
        "\r1, You are verified. "
        "\r By"
        "\r MobElectro Tech" ,#body
        settings.EMAIL_HOST_USER,
        [email],
    )
    return render(request,"Admin/sellerlist.html",{'msg':'Verified'})

def rejectseller(request,rid):
    data=tbl_seller.objects.get(id=rid)
    data.seller_status=2
    data.save()
    email=data.seller_email
    send_mail(
        'Respected Sir/Madam ',#subject
        "\rYour request was Rejected becacuse of"
        "\r1, You are not identified. "
        "\r2, if you have a proof of id , you will be accepted within two or three days."
        "\r By"
        "\r MobElectro Tech" ,#body
        settings.EMAIL_HOST_USER,
        [email],
    )
    return render(request,"Admin/sellerlist.html",{'msg':'Rejected'})

def acceptuser(request,aid):
    data=tbl_user.objects.get(id=aid)
    data.user_status=1
    data.save()
    email=data.user_email
    send_mail(
        'Respected Sir/Madam ',#subject
        "\rYour request was Accepted becacuse of"
        "\r1, You are verified. "
        "\r By"
        "\r MobElectro Tech" ,#body
        settings.EMAIL_HOST_USER,
        [email],
    )
    return render(request,"Admin/userlist.html",{'msg':'Verified'})

def rejectuser(request,rid):
    data=tbl_user.objects.get(id=rid)
    data.user_status=2
    data.save()
    email=data.seller_email
    send_mail(
        'Respected Sir/Madam ',#subject
        "\rYour request was Rejected becacuse of"
        "\r1, You are not identified. "
        "\r2, if you have a proof of id , you will be accepted within two or three days."
        "\r By"
        "\r MobElectro Tech" ,#body
        settings.EMAIL_HOST_USER,
        [email],
    )
    return render(request,"Admin/userlist.html",{'msg':'Rejected'})

def Homepage(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        admindata=tbl_admin.objects.get(id=request.session['aid'])
        total_categories = tbl_category.objects.count()
        total_services = tbl_service.objects.count()
        total_brands = tbl_brand.objects.count()
        total_models = tbl_model.objects.count()

        # Category wise service count
        category_data = tbl_category.objects.annotate(
            service_count=Count('tbl_service')
        )

        labels = [c.category_name for c in category_data]
        data = [c.service_count for c in category_data]

        context = {
            'admindata': admindata,
            'total_categories': total_categories,
            'total_services': total_services,
            'total_brands': total_brands,
            'total_models': total_models,
            'chart_labels': json.dumps(labels),
            'chart_data': json.dumps(data),
        }

        return render(request, "Admin/Homepage.html", context)

def Viewcomplaint(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        complaintdata=tbl_complaint.objects.filter(complaint_status=0)
        replied=tbl_complaint.objects.filter(complaint_status=1) 
        return render(request,"Admin/Viewcomplaint.html",{'complaintdata':complaintdata,'replied':replied})

def replycomp(request,cid):
    complaintdata=tbl_complaint.objects.get(id=cid)
    if request.method=="POST":
        reply=request.POST.get("txt_reply")
        complaintdata.complaint_reply=reply
        complaintdata.complaint_status=1
        complaintdata.save()
        return render(request,"Admin/Reply.html",{'msg':'Reply sent successfully'})
    else:
        return render(request,"Admin/Reply.html")



def Brand(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        branddata=tbl_brand.objects.all()
        if request.method=="POST":
            brand=request.POST.get("txt_name")
            brandcount=tbl_brand.objects.filter(brand_name=brand).count()
            if brandcount>0:
                return render(request,"Admin/Brand.html",{'msg':"Brand already exist"})
            else:
                tbl_brand.objects.create(brand_name=brand)
            return render(request,"Admin/Brand.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Brand.html",{'branddata':branddata})

def delbrand(request,bid):
    tbl_brand.objects.get(id=bid).delete()
    return redirect("Admin:Brand")

def Model(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        branddata=tbl_brand.objects.all()
        modeldata=tbl_model.objects.all()
        if request.method=="POST":  
            model=request.POST.get("txt_model")
            brand=tbl_brand.objects.get(id=request.POST.get("Brand"))
            modelcount=tbl_model.objects.filter(model_name=model).count()
            if modelcount>0:
                return render(request,"Admin/Model.html",{'msg':"Model already exist"})
            else:
                tbl_model.objects.create(model_name=model,brand=brand)
            return render(request,"Admin/Model.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/Model.html",{'branddata':branddata,'modeldata':modeldata})
def delmodel(request,mid):
    tbl_model.objects.get(id=mid).delete()
    return redirect("Admin:Model")

def service(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    else:
        servicedata=tbl_service.objects.all()
        categorydata=tbl_category.objects.all()
        if request.method=="POST":
            service=request.POST.get("txt_servicename")
            category=tbl_category.objects.get(id=request.POST.get("sel_category"))
            servicecount=tbl_service.objects.filter(service_name=service).count()
            if servicecount>0:
                return render(request,"Admin/service.html",{'msg':"Service already exist"})
            else:
                tbl_service.objects.create(service_name=service,category=category)
            return render(request,"Admin/service.html",{'msg':"Data Inserted"})
        else:
            return render(request,"Admin/service.html",{'servicedata':servicedata,'categorydata':categorydata})

def delservice(request,sid):
    tbl_service.objects.get(id=sid).delete()
    return redirect("Admin:service")

def CategoryServiceReport(request):
    categories = tbl_category.objects.annotate(
        total_services=Count('tbl_service')
    )

    # Prepare data for chart
    labels = [cat.category_name for cat in categories]
    data = [cat.total_services for cat in categories]

    context = {
        'categories': categories,
        'labels': json.dumps(labels),
        'data': json.dumps(data),
    }

    return render(request, 'Admin/CategoryServiceReport.html', context)

def BrandModelReport(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")

    brand_data = tbl_brand.objects.annotate(
        model_count=Count('tbl_model')
    )

    labels = [b.brand_name for b in brand_data]
    data = [b.model_count for b in brand_data]

    context = {
        'brand_data': brand_data,
        'chart_labels': json.dumps(labels),
        'chart_data': json.dumps(data),
    }

    return render(request, "Admin/BrandModelReport.html", context)
    

def logout(request):
    del request.session["aid"]
    return redirect("Guest:Login")