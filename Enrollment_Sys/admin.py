from django.contrib import admin
from .models import Instructor, Student, Course, Enrollment, Department
# Register your models here.
admin.site.register(Student)
admin.site.register(Instructor)
admin.site.register(Course)
admin.site.register(Department)
admin.site.register(Enrollment)
