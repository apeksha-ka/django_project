from django.contrib import admin

# Register your models here.
from .models import Course

class CourseAdmin(admin.ModelAdmin):
  list_display = ("title","duration","fee")
admin.site.register(Course, CourseAdmin)
