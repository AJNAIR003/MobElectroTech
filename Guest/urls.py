from django.urls import path
from Guest import views
app_name="Guest"

urlpatterns = [
    path('Newuser/',views.Newuser,name="Newuser"),
    path('AjaxPlace/',views.AjaxPlace,name='AjaxPlace'),
    path('Login/',views.Login,name="Login"),
    path('Newseller/',views.Newseller,name="Newseller"),
    path('indexpage/',views.indexpage,name="indexpage"),

]