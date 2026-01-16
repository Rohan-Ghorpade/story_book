from django.urls import path
from . import views,models
from django.contrib import admin


urlpatterns = [
    # /myapp/
    path('home/',views.index, name= "index"),
    # path('admin/', admin.site.urls),

    # /myaapp/books
    path('home/<slug:slug>/',views.books, name = "books"),

    # /myapp/id --> (in id) 
    path('home/books/<int:myapp_id>/', views.details ,name="details"),

    path("",views.login_view, name = "login"),

    path("logout/", views.logout_view, name="logout"),

    # path("", views.home, name = 'home'),

]


# urlpatterns = [
#     # /myapp/
#     path('',views.index.as_view(), name= "index"),
#     # path('admin/', admin.site.urls),

#     # /myapp/id --> (in id) 
#     path('<pk>',views.details.as_view(),name="details")
# ]