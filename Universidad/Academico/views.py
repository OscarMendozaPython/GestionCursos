from django.shortcuts import render, redirect
from .models import Curso
from Academico import views
from Academico import *

# Create your views here.
def home(request):
    cursos = Curso.objects.all()
    return render(request,'gestionCursos.html',{'cursos':cursos })

def registroCurso(request):
    codigo = request.POST['txtCodigo']
    nombre = request.POST['txtNombre']
    creditos = request.POST['txtCredito']
    
    curso = Curso.objects.create(codigo=codigo,nombre=nombre,creditos=creditos)
    return redirect('/')

def eliminarCurso(request,codigo):
    curso = Curso.objects.get(codigo=codigo)
    curso.delete()
    return redirect('/')
