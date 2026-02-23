from django.urls import path
from Seller import views
app_name="Seller"
urlpatterns = [
    path('Profile/',views.Profile,name="Profile"),
    path('EditProfile/',views.EditProfile,name="EditProfile"),
    path('ChangePassword/',views.ChangePassword,name="ChangePassword"),
    path('Homepage/',views.Homepage,name="Homepage"),
    
    path('AjaxSubCat/',views.AjaxSubCat,name="AjaxSubCat"),
    path('AjaxModel/',views.AjaxModel,name="AjaxModel"),
    path('Product/',views.Product,name="Product"),
    path('DeleteProduct/<int:pid>/',views.DeleteProduct,name="DeleteProduct"),
    path('Addgallery/<int:gid>/',views.Addgallery,name="Addgallery"),
    path('Deletegallery/<int:dgid>/',views.Deletegallery,name="Deletegallery"),
    path('Addstock/<int:sid>/',views.Addstock,name="Addstock"),
    path('Deletestock/<int:dsid>/',views.Deletestock,name="Deletestock"),

    path('myservices/',views.myservices,name="myservices"),
    path('Ajaxservice/',views.Ajaxservice,name="Ajaxservice"),
    path('deleteservice/<int:dsid>/',views.deleteservice,name="deleteservice"),
    path('viewbooking/',views.viewbooking,name="viewbooking"),
    path('Pack/<int:bid>/',views.Pack,name="Pack"),
    path('Ship/<int:sid>/',views.Ship,name="Ship"),
    path('outfordelivery/<int:oid>/',views.outfordelivery,name="outfordelivery"),
    path('Delivery/<int:did>/',views.Delivery,name="Delivery"),
    path('servicebooking/',views.servicebooking,name="servicebooking"),
    path('ServiceBookingAccept/<int:sid>/',views.ServiceBookingAccept,name="ServiceBookingAccept"),
    path('ServiceBookingReject/<int:sid>/',views.ServiceBookingReject,name="ServiceBookingReject"),
    path('ServiceBookingStart/<int:sid>/',views.ServiceBookingStart,name="ServiceBookingStart"),
    path('ServiceBookingCompleted/<int:sid>/',views.ServiceBookingCompleted,name="ServiceBookingCompleted"),
    path('sellerrating/', views.sellerrating, name="sellerrating"),

    path('logout/',views.logout,name="logout")


]
