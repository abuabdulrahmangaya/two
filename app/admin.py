from django.contrib import admin
from .models import Member
# Register your models here.
class Mama(admin.ModelAdmin):
    list_display=('first_name','last_name')
admin.site.register(Member,Mama)