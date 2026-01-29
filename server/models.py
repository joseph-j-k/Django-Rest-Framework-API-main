from django.db import models

class District(models.Model):
    district_id   = models.AutoField(primary_key=True)
    district_name = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'tbl_district'

    def __str__(self):
        return self.district_name
    


class Place(models.Model):
    place_id    = models.AutoField(primary_key=True)
    place_name  = models.CharField(max_length=100)
    district    = models.ForeignKey(District, on_delete=models.CASCADE, db_column='district_id')

    class Meta:
        db_table = 'tbl_place'

    def __str__(self):
        return self.place_name
    


class Location(models.Model):
    location_id   = models.AutoField(primary_key=True)
    location_name = models.CharField(max_length=100)
    place         = models.ForeignKey(Place, on_delete=models.CASCADE, db_column='place_id')

    class Meta:
        db_table = 'tbl_location'

    def __str__(self):
        return self.location_name
    



class   User(models.Model):
    user_id     = models.AutoField(primary_key=True)
    user_name   = models.CharField(max_length=100)
    user_email  = models.EmailField(unique=True)
    user_password = models.CharField(max_length=128)
    user_photo  = models.FileField(upload_to='Assets/user_photos/', blank=True, null=True)
    location    = models.ForeignKey(Location, on_delete=models.CASCADE, db_column='location_id')
    user_status = models.BooleanField(default=True)

    class Meta:
        db_table = 'tbl_user'

    def __str__(self):
        return self.user_name