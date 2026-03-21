from django.urls import path
from User import views
app_name="User"

urlpatterns = [
    path('Profile/',views.Profile,name="Profile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('Homepage/',views.Homepage,name="Homepage"),
    path('Complaint/',views.Complaint,name="Complaint"),
    path('delcomplaint/<int:dcid>',views. delcomplaint,name="delcomplaint"),
    path('viewproduct/',views.viewproduct,name="viewproduct"),
    path('Ajaxmodel/',views.Ajaxmodel,name="Ajaxmodel"),
    path('Ajaxsubcat/',views.Ajaxsubcat,name="Ajaxsubcat"),
    path('viewmore/<int:pid>',views.viewmore,name="viewmore"),
    path('addtocart/<int:ptid>',views.addtocart,name="addtocart"),
    path('MyCart/', views.MyCart, name='MyCart'),
    path('DelCart/<int:did>/', views.DelCart, name='DelCart'),
    path('CartQty/', views.CartQty, name='CartQty'),
    path('payment/', views.payment, name='payment'),
    path('Mybooking/', views.Mybooking, name='Mybooking'),
    path('Bookservice/<int:pbid>/', views.Bookservice, name='Bookservice'),
    path('Myservice/', views.Myservice, name='Myservice'),
    path('sellerComplaint/<int:sid>/', views.sellerComplaint, name='sellerComplaint'),
    path('externalservice/', views.externalservice, name='externalservice'),
    path('rating/<int:mid>',views.rating,name="rating"), 
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),
    path('myexternalservice/',views.myexternalservice,name='myexternalservice'),
    path('extservicepayment/<int:id>/', views.extservicepayment, name='extservicepayment'),
    path('servicepayment/<int:id>/', views.servicepayment, name='servicepayment'),
    path('logout/',views.logout,name='logout'),

]
