from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Adherent, Cotisation
from .forms import AdherentForm, CotisationForm

@login_required
def adherent_list(request):
    adherents = Adherent.objects.all()
    return render(request, 'gestion/liste_adherents.html', {'adherents': adherents})

@login_required
def adherent_detail(request, pk):
    adherent = get_object_or_404(Adherent, pk=pk)
    return render(request, 'gestion/detail_adherent.html', {'adherent': adherent})

@login_required
def adherent_create(request):
    if request.method == 'POST':
        form = AdherentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gestion:adherent_list')
    else:
        form = AdherentForm()
    return render(request, 'gestion/adherent_form.html', {'form': form})

@login_required
def adherent_update(request, pk):
    adherent = get_object_or_404(Adherent, pk=pk)
    if request.method == 'POST':
        form = AdherentForm(request.POST, instance=adherent)
        if form.is_valid():
            form.save()
            return redirect('gestion:adherent_detail', pk=adherent.pk)
    else:
        form = AdherentForm(instance=adherent)
    return render(request, 'gestion/adherent_form.html', {'form': form})

@login_required
def cotisation_list(request):
    cotisations = Cotisation.objects.all().select_related('adherent')
    return render(request, 'gestion/liste_cotisations.html', {'cotisations': cotisations})

@login_required
def cotisation_create(request):
    initial = {}
    if 'adherent' in request.GET:
        initial['adherent'] = request.GET['adherent']
    if request.method == 'POST':
        form = CotisationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gestion:cotisation_list')
    else:
        form = CotisationForm(initial=initial)
    return render(request, 'gestion/cotisation_form.html', {'form': form})

@login_required
def cotisation_update(request, pk):
    cotisation = get_object_or_404(Cotisation, pk=pk)
    if request.method == 'POST':
        form = CotisationForm(request.POST, instance=cotisation)
        if form.is_valid():
            form.save()
            return redirect('gestion:cotisation_list')
    else:
        form = CotisationForm(instance=cotisation)
    return render(request, 'gestion/cotisation_form.html', {'form': form})

@login_required
def cotisation_delete(request, pk):
    cotisation = get_object_or_404(Cotisation, pk=pk)
    if request.method == 'POST':
        cotisation.delete()
        return redirect('gestion:cotisation_list')
    return render(request, 'gestion/cotisation_confirm_delete.html', {'cotisation': cotisation})
