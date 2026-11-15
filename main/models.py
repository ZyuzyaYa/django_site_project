from django.db import models

# Create your models here.
class MapStats(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название карты')
    mathes = models.IntegerField(default=0, verbose_name='Матчей сыграно')
    winrate = models.FloatField(default=0.0, verbose_name='Процент побед')
    kd_ratio = models.FloatField(default=0.0, verbose_name='Средний K/D')

    def __str__(self):
        return self.name