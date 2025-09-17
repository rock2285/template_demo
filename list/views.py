from django.shortcuts import render
from django.views import View
from .models import Thing

# Create your views here.
class Home(View):
  def get(self,request):
    return render(request, 'index.html')
  def post(self,request):
    name = request.POST["name"]
    number = request.POST["number"] 
    if number.isdigit() or number[0] == "-" and number[1:].isdigit():
      newThing = Thing(name=name,number=number)
      newThing.save()
      message="things are good"
      theList=list(Thing.objects.all().values())
    else:
      message = "invalid number, must be integer"
    return render(request, 'index.html',{"message":message,"data":theList})