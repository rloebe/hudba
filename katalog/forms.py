from django import forms

from .models import Hudebnik


class HudebnikForm(forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ["jmeno", "zanr", "rok_zalozeni", "popis"]
