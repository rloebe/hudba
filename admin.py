from django.contrib import admin

from .models import Hudebnik, Pisen


class PisenInline(admin.TabularInline):
    model = Pisen
    extra = 1


@admin.register(Hudebnik)
class HudebnikAdmin(admin.ModelAdmin):
    list_display = ["jmeno", "zanr", "rok_zalozeni"]
    inlines = [PisenInline]


@admin.register(Pisen)
class PisenAdmin(admin.ModelAdmin):
    list_display = ["nazev", "hudebnik", "delka", "rok_vydani"]
