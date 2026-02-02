from rest_framework import serializers
from .models import (UserProfile, Country, City, Hotel, Service, ImageHotel,
                     ImageRoom, Room, Review, BookingHotel)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'profile_image']

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ('id', 'country_name', 'country_image')

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ('id', 'city_name', 'city_image')

class ImageHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageHotel
        fields = '__all__'

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ('id', 'service_name', 'service_image')

class HotelListSerializer(serializers.ModelSerializer):
    city = CityListSerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ('id','hotel_name','hotel_image','city','get_avg_rating', 'get_count_rating')

    def get_avg_rating(self, obj):
        return obj.get_ave_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

class CountryDetailSerializer(serializers.ModelSerializer):
    country = HotelListSerializer(read_only=True, many=True)
    class Meta:
        model = Country
        fields = ('id', 'country_name', 'country_image', 'country')

class CityDetailSerializer(serializers.ModelSerializer):
    city = HotelListSerializer(read_only=True, many=True)
    class Meta:
        model = City
        fields = ('id', 'city_name', 'city_image', 'city')

class ImageRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageRoom
        fields = '__all__'

class RoomSerializer(serializers.ModelSerializer):
    hotel = HotelListSerializer(read_only=True)
    class Meta:
        model = Room
        fields = ('id', 'room_name', 'room_image', 'room_type', 'room_status', 'hotel', 'price')

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class BookingHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingHotel
        fields = '__all__'

class HotelDetailSerializer(serializers.ModelSerializer):
    country = CountryListSerializer(read_only=True)
    city = CityListSerializer(read_only=True)
    service =ServiceSerializer(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ('id', 'hotel_name', 'country', 'city', 'service',
                  'hotel_image', 'address', 'service', 'description', 'get_avg_rating', 'get_count_rating')

    def get_avg_rating(self, obj):
        return obj.get_ave_rating()


    def get_count_rating(self, obj):
        return obj.get_count_rating()