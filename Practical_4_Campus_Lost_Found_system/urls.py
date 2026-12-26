"""
URL configuration for Practical_4_Campus_Lost_Found_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from .import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name="home"),
    path('register/',views.register,name="register"),
    path('dashboard/',views.dashboard,name="dashboard"),
    path('login/',views.login_user,name="login"),
    path('lost_item/',include('Lost_item.urls')),
    path('found_item/',include('Found_item.urls')),
    path('search_items/',views.search_items,name="search_items"),
    path('search_inlost/<str:name>',views.search_inlost,name="search_inlost"),
    path('search_infound/<str:name>',views.search_infound,name="search_infound"),
    path('myreport/',views.myreport,name="myreport"),
    path('logout/',views.logout_user,name="logout"),
]
urlpatterns +=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
