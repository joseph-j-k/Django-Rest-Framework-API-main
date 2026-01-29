from rest_framework import serializers
from .models import *


class DistrictSerializer(serializers.ModelSerializer):
    class Meta:
        model  = District
        fields = ['district_id', 'district_name']


class PlaceSerializer(serializers.ModelSerializer):
    # read-only flattened fields
    district_id   = serializers.IntegerField(source='district.district_id', read_only=True)
    district_name = serializers.CharField(source='district.district_name', read_only=True)

    # write-only field used only for create/update
    district = serializers.PrimaryKeyRelatedField(
        queryset=District.objects.all(),
        write_only=True,
        required=True,
        help_text="ID of existing district"
    )

    class Meta:
        model  = Place
        fields = ['place_id', 'place_name', 'district', 'district_id', 'district_name']
        extra_kwargs = {'district': {'write_only': True, 'required': True}}


class LocationSerializer(serializers.ModelSerializer):
    # read-only flattened fields
    place_id     = serializers.IntegerField(source='place.place_id',   read_only=True)
    place_name   = serializers.CharField(source='place.place_name',    read_only=True)
    district_id = serializers.CharField(source='place.district.district_id', read_only=True)
    district_name = serializers.CharField(source='place.district.district_name', read_only=True)

    # write-only FK
    place = serializers.PrimaryKeyRelatedField(
        queryset=Place.objects.all(),
        write_only=True,
        required=True
    )

    class Meta:
        model  = Location
        fields = [
            'location_id',
            'location_name',
            'place',          # write-only
            'place_id',
            'place_name',
            'district_name',
            'district_id'
        ]
        extra_kwargs = {'place': {'write_only': True, 'required': True}}




class UserSerializer(serializers.ModelSerializer):
    # read-only flattened location info
    location_id     = serializers.IntegerField(source='location.location_id', read_only=True)
    location_name   = serializers.CharField(source='location.location_name',  read_only=True)
    place_id     = serializers.IntegerField(source='location.place.place_id',   read_only=True)
    place_name   = serializers.CharField(source='location.place.place_name',    read_only=True)
    district_id = serializers.CharField(source='location.place.district.district_id', read_only=True)
    district_name   = serializers.CharField(source='location.place.district.district_name', read_only=True)

    # write-only FK
    location = serializers.PrimaryKeyRelatedField(
        queryset=Location.objects.all(),
        write_only=True,
        required=True
    )

    class Meta:
        model  = User
        fields = [
            'user_id','user_name','user_email','user_password','user_photo',
            'location','location_id','location_name','district_name','user_status','district_id',
            'place_id','place_name'
        ]
        extra_kwargs = {
            'location': {'write_only': True, 'required': True},
            'user_password': {'write_only': True}
        }