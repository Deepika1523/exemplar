from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .forms import LokiForm
from .models import Loki


def loki_search_view(request):
    query = request.GET.get("q")
    loki_obj = None

    if query:
        try:
            loki_obj = Loki.objects.get(id=int(query))
        except (ValueError, Loki.DoesNotExist):
            pass

    return render(request, "loki/search.html", {
        "object": loki_obj
    })


@login_required
def loki_create_view(request):
    form = LokiForm(request.POST or None)
    context = {
        "form": form
    }

    if request.method == "POST":
        if form.is_valid():
            loki_obj = form.save() 
            context['object']= loki_obj
            context['created'] = True# ✅ ModelForm saves automatically
            #return redirect("loki-detail", id=loki_obj.id)

    return render(request, "loki/create.html", {
        "form": form
    })


def loki_detail_view(request, id):
    loki_obj = get_object_or_404(Loki, id=id)
    return render(request, "loki/detail.html", {
        "object": loki_obj
    })
