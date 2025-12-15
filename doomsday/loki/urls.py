from django.urls import path
from .views import loki_detail_view
from django.shortcuts import render



from .models import Loki

def loki_detail_view(request, id):
    loki_obj = None
    if id is not None:
        loki_obj = Loki.objects.get(id=id)
    context = {
        "object": loki_obj, 
    }
    return render(request, "loki/detail.html", context=context)

urlpatterns = [
    path('<int:id>/', loki_detail_view, name='loki-detail'),
]


