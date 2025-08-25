from django.contrib import admin
from .models import Department, Course
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display=('id','name','slug'); prepopulated_fields={'slug':('name',)}
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display=('id','title','department','teacher','price','status','created_at')
    list_filter=('status','department'); search_fields=('title','description'); autocomplete_fields=('department','teacher')
