from .serializers import BlogPostSerializer
from .models import BlogPost
from rest_framework import viewsets
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser

class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    

@csrf_exempt
def blogpost_list(request):
    if request.method == 'GET':
        blogposts = BlogPost.objects.all()
        serializer = BlogPostSerializer(blogposts, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method == 'POST':
        data = JSONParser().parse(request)
        serializer = BlogPostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data, status=201)
        return JsonResponse(serializer.errors, status=400)
      
      
@csrf_exempt
def blogpost_detail(request, pk):
    try:
        blogpost = BlogPost.objects.get(pk=pk)
    except BlogPost.DoesNotExist:
        return JsonResponse({'message': 'The blog post does not exist'}, status=404)

    if request.method == 'GET':
        serializer = BlogPostSerializer(blogpost)
        return JsonResponse(serializer.data)

    elif request.method == 'PUT':
        data = JSONParser().parse(request)
        serializer = BlogPostSerializer(blogpost, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
        return JsonResponse(serializer.errors, status=400)

    elif request.method == 'DELETE':
        blogpost.delete()
        return JsonResponse({'message': 'Blog post was deleted successfully!'}, status=204)