from rest_framework import serializers
from .models import BlogPost


### <----------------------------------------------------Using Serializer class-----------------------------------------------------------------> ###
# class BlogPostSerializer(serializers.Serializer):
#   id = serializers.ReadOnlyField()
#   title = serializers.CharField(max_length=200)
#   content = serializers.CharField()
#   image = serializers.ImageField(required=False, allow_null=True)
#   author = serializers.CharField(max_length=100)
#   tags = serializers.CharField(max_length=200, required=False, allow_blank=True)
  
#   def create(self, validated_data):
#     """
#     Create and return a new `BlogPost` instance, given the validated data.
#     """
    
#     return BlogPost.objects.create(**validated_data)
  
#   def update(self, instance, validated_data):
    # """
    # Update and return an existing `BlogPost` instance, given the validated data.
    # """
    
    # instance.title = validated_data.get('title', instance.title)
    # instance.content = validated_data.get('content', instance.content)
    # instance.image = validated_data.get('image', instance.image)
    # instance.author = validated_data.get('author', instance.author)
    # instance.tags = validated_data.get('tags', instance.tags)
    # instance.save()
    # return instance
  
  
### <----------------------------------------------------Using ModelSerializer class-----------------------------------------------------------------> ###
class BlogPostSerializer(serializers.ModelSerializer):
  class Meta:
    model = BlogPost
    fields = ['id', 'title', 'content', 'image', 'author', 'tags', 'created_at', 'updated_at']
    read_only_fields = ['id', 'created_at', 'updated_at']
  