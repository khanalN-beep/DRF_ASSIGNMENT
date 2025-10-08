from rest_framework import serializers
from rest_framework import serializers

from movielist_app.models import Movie, StreamPlatform, Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

def check_len(value):
    if len(value) < 3:
        raise serializers.ValidationError('Must have at least 3 characters')

class MovieSerializer(serializers.Serializer):
    name_length = serializers.SerializerMethodField()
    movie_Review = ReviewSerializer(many=True, read_only=True)



    class Meta:
        model = Movie
        fields = '__all__'

    def get_name_length(self, obj):
        return len(obj.title)



    # title = serializers.CharField(max_length=100, validators=[check_len])
    # description = serializers.CharField(max_length=500, validators=[check_len])
    # def create(self, validated_data):
    #     return Movie.objects.create(**validated_data)
    # def update(self, instance, validated_data):
    #     instance.title = validated_data.get('title', instance.title)
    #     instance.description = validated_data.get('description', instance.description)
    #     instance.save()
    #     return instance
    #
    #
    # def validate_title(self, title):
    #     if not title[0].isupper():
    #         raise serializers.ValidationError('Title first letter is not uppercase')
    #     return title
    #
    # def validate(self, attrs):
    #     title = attrs.get('title', '')
    #     description = attrs.get('description', '')
    #     if title and description and title == description:
    #         raise serializers.ValidationError('Title and Description should not be the same')
    #     return attrs

class PlatformSerializer(serializers.HyperlinkedModelSerializer):
    # watchlist_StreamPlatform = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    movie_StreamPlatform = MovieSerializer(many=True, read_only=True)
    # watchlist_StreamPlatform = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='movie_detail')
    # watchlist_StreamPlatform = serializers.SlugRelatedField(many=True, read_only=True, slug_field='title')
    name_length = serializers.SerializerMethodField()

    # url = serializers.HyperlinkedIdentityField(
    #     view_name='stream_platform_detail',
    #     lookup_field='pk'
    # )
    class Meta:
        model = StreamPlatform
        # fields = ['url', 'name','about', 'website', 'name_length', 'watchlist_StreamPlatform' ]
        fields = "__all__"
        # extra_kwargs = {'website': {'write_only': True}}
    def get_name_length(self, obj):
       return len(obj.name)



