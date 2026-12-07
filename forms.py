from django import forms

from .models import Hudebnik, Pisen


class HudebnikForm(forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ["jmeno", "zanr", "rok_zalozeni", "popis"]


class PisenForm(forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ["nazev", "delka", "rok_vydani"]
