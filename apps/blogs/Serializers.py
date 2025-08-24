from rest_framework import serializers

from apps.blogs.models import PostModel


class PostSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostModel
        fields = '__all__'

