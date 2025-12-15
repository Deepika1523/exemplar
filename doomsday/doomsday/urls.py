from django.contrib import admin
from django.urls import path


from accounts.views import (
    login_view,
    logout_view, 
    register_view
) 
from loki.views import (
    loki_create_view,
    loki_detail_view,
    loki_search_view
)
from .views import home_view

urlpatterns = [
    path('', home_view, name='home'),
    path('loki/', loki_search_view, name='loki-search'),
    path('create/',loki_create_view, name='loki-create'),
    path('loki/<int:id>/', loki_detail_view, name='loki-detail'),

    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register_view, name='register'),
]
