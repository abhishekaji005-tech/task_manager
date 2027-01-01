from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from tasks.models import project,Task
from tasks.serializers import ProjectSerializer,TaskSerializer
from django.shortcuts import get_object_or_404
from rest_framework import status
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
# Create your views here.

class ProjectListCreateView(APIView):

    def get(self,request):

        data = project.objects.all()

        serializer = ProjectSerializer(data , many= True)

        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)

    def post(self,request):

        serializer = ProjectSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response("data added successfully",status=status.HTTP_201_CREATED)

        return Response("invalid data",status=status.HTTP_400_BAD_REQUEST)

@method_decorator(csrf_exempt,name="dispatch")
class projectRetreiveUpdateDeleteView(APIView):

    def get_object(self,pk):

        return get_object_or_404(project , id = pk)

#the method get_object is used to get the object of the project with the given id,
# if not found it will return 404 error

# to retrive a specific object from the model project

    def get(self,request,pk):

        data = self.get_object(pk)
        serializer = ProjectSerializer(data)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self,request,pk):

        data = self.get_object(pk)

        serializer = ProjectSerializer(data.delete())

        return Response("data deleted successfully",status=status.HTTP_200_OK)

    def put(self,request,pk):

        data = self.get_object(pk)

        serializer = ProjectSerializer(data,data=request.data)

        if serializer.is_valid():

            
            serializer.save()

            return Response ("data updated",status=status.HTTP_200_OK)

        return Response("invalid data",status=status.HTTP_400_BAD_REQUEST)