from django.shortcuts import get_object_or_404, render
from .models import Room

def room_list(request):
    rooms = Room.objects.all()
    return render(request, "booking/room_list.html", {"rooms": rooms}) 

def room_detail(request, id):
    room = get_object_or_404(Room, id=id)
    return render(request,"booking/room_detail.html", {"room": room})
    
    
