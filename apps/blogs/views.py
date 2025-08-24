from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from yaml import serialize

from apps.blogs.Serializers import PostSerializers
from apps.blogs.models import PostModel


@api_view(['GET', 'POST'])
def post_list_create(request):
    if request.method == 'GET':
        posts = PostModel.objects.all()
        serializer = PostSerializers(posts, many=True)
        return Response(serializer.data)

    elif request.method == 'GET':
        serializer = PostSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def post_detail(request, pk):
    try:
        post = PostModel.objects.get(pk=pk)
    except PostModel.DoesNotExist:
        return Response({'error: "Post not found"'}, status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = PostSerializers(post)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = PostSerializers(post, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)

    elif request.method == 'PATCH':
        serializer = PostSerializers(post, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETED':
        post.delete()
        return Response(status.HTTP_400_BAD_REQUEST)


