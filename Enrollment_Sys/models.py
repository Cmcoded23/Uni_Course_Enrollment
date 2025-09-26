from django.db import models
from django.db.models import Count, Max
# Create your models here.


class Department(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=15)
    code = models.CharField(max_length=7)

    def __str__(self):
        return self.code


class Student(models.Model):
    name = models.CharField()
    date_of_birth = models.DateField()
    Registration_no = models.CharField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    courses = models.ManyToManyField(Course, through="Enrollment")

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} Enrolled"


class Instructor(models.Model):
    name = models.CharField()
    post_choice = {
        "lecturer": "Lecturer",
        "Professor": "Professor"
    }
    post = models.CharField(choices=post_choice)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


def all_stud(course_code):
    get_course = Course.objects.get(code__contains=course_code)
    search = Enrollment.objects.filter(course=get_course)
    return search


def enroll_than_four():
    group = Enrollment.objects.values(
        "student__name").annotate(t_count=Count('course'))
    for each in group:
        if each.get("t_count") >= 4:
            return each


def most_popular_course():
    courses = Course.objects.annotate(stud_no=Count('student'))
    popular_courses = courses.order_by('-stud_no')
    return popular_courses.first()
