from django.shortcuts import get_object_or_404, redirect, render
from bancos.models import Banco
def index(request):
    bancos = Banco.objects.filter(user=request.user).order_by('nome')
    return render(request, 'bancos/bancos.html',{'bancos':bancos})
# Create your views here.
def bancos_insert(request):
    if request.method == 'POST':
        Banco.objects.create(
            codigo=request.POST.get("codigo"),
            nome= request.POST.get("nome"),
            user = request.user,
        )
        return redirect('bancos_index')
    return redirect('bancos_index')

def bancos_edit(request, id):
    banco=get_object_or_404(Banco, id=id,user=request.user)
    if request.method=='POST':
        banco.codigo=request.POST.get('codigo')
        banco.nome=request.POST.get('nome')
        banco.save()
        return redirect('bancos_index')
    return render(request, 'bancos/bancos_edit.html ', {'banco': banco})