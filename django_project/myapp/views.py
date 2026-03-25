from django.http import HttpResponse
from django.http import JsonResponse
from .models import Course
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.template import loader
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Course
from .serializers import CourseSerializer 

def home(request):
    return HttpResponse("Course Page")
# Create your views here.

@csrf_exempt
def get_courses(request):
    if request.method == "GET":
        courses = Course.objects.all()
        data = []

        for course in courses:
            data.append({
                "id": course.id,
                "title": course.title,
                "duration": course.duration,
                "fee": course.fee
            })

        return JsonResponse(data, safe=False) 
    
@csrf_exempt
def create_course(request):
    if request.method == "POST":
        data = json.loads(request.body)

        Course.objects.create(
            title=data['title'],
            duration=data['duration'],
            fee=data['fee']
        )

        return JsonResponse({"message": "Course created"})
    
@csrf_exempt
def delete_course(request, id):
    if request.method == "DELETE":
        course = Course.objects.get(id=id)
        course.delete()   
        return JsonResponse({"message": "Course deleted"})

@csrf_exempt
def update_course(request, id):
    if request.method == "PATCH":
        try:
            data = json.loads(request.body)

            course = Course.objects.get(id=id)

            course.title = data.get("title", course.title)
            course.duration = data.get("duration", course.duration)
            course.fee = data.get("fee", course.fee)

            course.save()         

            return JsonResponse({"message": "Course updated successfully"})

        except Course.DoesNotExist: 
            return JsonResponse({"message": "Course ID not found. It may be deleted."})


def course(request):
  mycourse = Course.objects.all().values()
  template = loader.get_template('course.html')
  context = {
    'mycourse': mycourse,
  }
  return HttpResponse(template.render(context, request))     


@api_view(['GET', 'POST'])
def course_list(request):
    
    if request.method == 'GET':
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)    

    if request.method == 'POST':
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()   
            return Response(serializer.data)
        return Response(serializer.errors)                
