from django.db import models


class Hudebnik(models.Model):
    jmeno = models.CharField(max_length=100)
    zanr = models.CharField(max_length=50)
    rok_zalozeni = models.IntegerField()
    popis = models.TextField(blank=True)

    class Meta:
        ordering = ["jmeno"]

    def __str__(self):
        return self.jmeno


class Pisen(models.Model):
    nazev = models.CharField(max_length=200)
    delka = models.PositiveIntegerField()
    rok_vydani = models.IntegerField()
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name="pisne",
    )

    class Meta:
        ordering = ["nazev"]

    def __str__(self):
        return self.nazev

    def delka_formatovana(self):
        minuty = self.delka // 60
        sekundy = self.delka % 60
        return f"{minuty}:{sekundy:02d}"
