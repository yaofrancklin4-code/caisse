from django import forms
from .models import Adherent, Cotisation

class AdherentForm(forms.ModelForm):
    class Meta:
        model = Adherent
        fields = ['nom', 'prenom', 'date_naissance', 'numero_securite_sociale']
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }

class CotisationForm(forms.ModelForm):
    class Meta:
        model = Cotisation
        fields = ['montant', 'date_versement', 'adherent']
        widgets = {
            'date_versement': forms.DateInput(attrs={'type': 'date'}),
        }
