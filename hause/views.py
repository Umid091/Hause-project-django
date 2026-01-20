from encodings.rot_13 import rot13_map
from http.cookiejar import request_port
from multiprocessing.connection import address_type

from django.shortcuts import render, redirect,get_object_or_404
from .models import House
from django.views import View
from django.shortcuts import render,redirect,get_object_or_404

class ListView(View):
    def get(self,request):
        house=House.objects.all()
        return render(request, 'index.html', {'data':house})

class DetailsView(View):
    def get(self, request, pk):
        house = House.objects.filter(id=pk).first()
        return render(request, 'detail.html', {'house': house})


class CreateView(View):
    def get(self, request):
        return render(request, 'create.html')

    def post(self,request):
        title=request.POST.get('title')
        address=request.POST.get('address')
        price=request.POST.get('price')
        rooms=request.POST.get('rooms')
        description=request.POST.get('description')
        created_at=request.POST.get('created_at')

        house=House.objects.create(
            title=title,
            address=address,
            price=price,
            rooms=rooms,
            description=description,
            created_at=created_at,
        )
        house.save()
        return redirect('hause:house_list')

class UpdateView(View):
    def get(self, request, pk):
        house = House.objects.filter(id=pk).first()
        return render(request, 'update.html', {'house': house})

    def post(self, request, pk):
        house = House.objects.filter(id=pk).first()
        if house:
            house.title = request.POST.get('title')
            house.address = request.POST.get('address')
            house.price = request.POST.get('price')
            house.rooms = request.POST.get('rooms')
            house.description = request.POST.get('description')

            house.save()
        return redirect('hause:house_list'  )


class DeleteView(View):
    def get(self, request, pk):
        house = get_object_or_404(House, id=pk)
        return render(request, 'delete.html', {'house': house})

    def post(self, request, pk):
        house = get_object_or_404(House, id=pk)
        house.delete()
        return redirect('hause:house_list')