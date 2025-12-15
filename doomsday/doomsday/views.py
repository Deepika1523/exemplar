from django.shortcuts import render
from loki.models import Loki

def home_view(request):
    loki_obj = Loki.objects.order_by('?').first()   # one random object
    loki_queryset = Loki.objects.all()              # all objects

    context = {
        "object": loki_obj,
        "object_list": loki_queryset,
    }
    return render(request, "home-view.html", context)
