from django.urls import path
from Admin import views
app_name="Admin"

urlpatterns = [
     path('District/',views.District,name="District"),
     path('Category/',views. Category,name="Category"),
     path('Adminreg/',views. Adminreg,name="Adminreg"),
     path('deldistrict/<int:did>',views. deldistrict,name="deldistrict"),
     path('delcategory/<int:cid>',views. delcategory,name="delcategory"),
     path('deladmin/<int:aid>',views. deladmin,name="deladmin"),
     path('editdistrict/<int:edid>',views. editdistrict,name="editdistrict"),
     path('editcategory/<int:ecid>',views. editcategory,name="editcategory"),
     path('editadmin/<int:eaid>',views. editadmin,name="editadmin"),
     path('Place/',views. Place,name="Place"),
     path('editplace/<int:epid>',views. editplace,name="editplace"),
     path('delplace/<int:dpid>',views. delplace,name="delplace"),
     path('Subcategory/',views. Subcategory,name="Subcategory"),
     path('editsubcat/<int:escid>',views. editsubcat,name="editsubcat"),
     path('delsubcat/<int:dscid>',views. delsubcat,name="delsubcat"),
     path('Department/',views. Department,name="Department"),
     path('editdept/<int:edid>',views. editdept,name="editdept"),
     path('deldept/<int:edid>',views. deldept,name="deldept"),
     path('Designation/',views. Designation,name="Designation"),
     path('editdesig/<int:edesid>',views. editdesig,name="editdesig"),
     path('deldesig/<int:edesid>',views. deldesig,name="deldesig"),

     path('Employee/',views. Employee,name="Employee"),
     path('editemployee/<int:eeid>',views. editemployee,name="editemployee"),
     path('delemployee/<int:deid>',views. delemployee,name="delemployee"),

     path('userlist/',views. userlist,name="userlist"),
     path('sellerlist/',views. sellerlist,name="sellerlist"),
     path('acceptseller/<int:aid>/',views.acceptseller,name="acceptseller"),
     path('rejectseller/<int:rid>/',views.rejectseller,name="rejectseller"),
     
     path('acceptuser/<int:aid>/',views.acceptuser,name="acceptuser"),
     path('rejectuser/<int:rid>/',views.rejectuser,name="rejectuser"),
     path('Homepage/',views. Homepage,name="Homepage"),
     path('Viewcomplaint/',views. Viewcomplaint,name="Viewcomplaint"),
     path('replycomp/<int:cid>/',views. replycomp,name="replycomp"),


     path('Brand/',views.Brand,name="Brand"),
     path('delbrand/<int:bid>',views.delbrand,name="delbrand"),

     path('Model/',views.Model,name="Model"),
     path('delmodel/<int:mid>',views.delmodel,name="delmodel"),

     path('service/',views.service,name="service"),
     path('delservice/<int:sid>',views.delservice,name="delservice"),

     path('CategoryServiceReport/', views.CategoryServiceReport, name='CategoryServiceReport'),
     path('BrandModelReport/', views.BrandModelReport, name="BrandModelReport"),

     path('logout/',views.logout,name="logout")

]
