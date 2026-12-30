from django.db import models
class Room(models.Model):

    ROOM_TYPE_CHOICES = [
        ('single','на одного'),
        ('double', 'на двох'),
    ]
    name = models.CharField(max_length=100)
    capacity = models.IntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    location = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='apartmens/', null=True, blank=True)
    room_type = models.CharField(max_length=100, choices=ROOM_TYPE_CHOICES)


    def __str__(self):
        return self.name

class Booking(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Нове бронювання'),
        ('confirmed', 'Підтверджено'),
        ('cancelled', 'Скасовано'),
    ]

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    customer_telephone = models.CharField(max_length=50)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)

    status = models.CharField(max_length=20, choices= STATUS_CHOICES, default='pending')

    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='booking', null=True, blank=True)   
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
            return f'Booking {self,id} for {self.room.name} from {self.start_date} to {self.end_date}'


#python manage.py  runserver

