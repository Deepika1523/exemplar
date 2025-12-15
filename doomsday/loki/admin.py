from django.contrib import admin

# Register your models here.
from .models import Loki

class LokiAdmin(admin.ModelAdmin):
    list_display = ['id','title', 'content'] 
    search_fields = ['title', 'content']

admin.site.register(Loki, LokiAdmin)