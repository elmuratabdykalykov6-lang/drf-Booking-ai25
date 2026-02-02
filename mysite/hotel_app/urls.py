from rest_framework import routers
from .views import (UserProfileViewSet, CountryListViewSet, CountryDetailViewSet, CityListViewSet,
                    CityDetailViewSet, HotelDetailViewSet, HotelListViewSet, ServiceViewSet, ImageHotelViewSet,
                    ImageRoomViewSet, RoomViewSet, ReviewViewSet, BookingHotelViewSet, CustomLoginView,
                    LogoutView, RegisterView)
from django.urls import path, include


routers = routers.DefaultRouter()

routers.register('user', UserProfileViewSet, basename='user')
routers.register('service', ServiceViewSet, basename='service')
routers.register('image_hotel', ImageHotelViewSet, basename='image_hotel')
routers.register('image_room', ImageRoomViewSet, basename='image_room')
routers.register('room', RoomViewSet, basename='room')
routers.register('review', ReviewViewSet, basename='review')
routers.register('booking', BookingHotelViewSet, basename='booking')

urlpatterns = [
    path('', include(routers.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('country/', CountryListViewSet.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailViewSet.as_view(), name='country_detail'),

    path('city/', CityListViewSet.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailViewSet.as_view(), name='city_detail'),

    path('hotel/', HotelListViewSet.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailViewSet.as_view(), name='hotel_detail'),
]
