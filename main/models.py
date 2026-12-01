from django.db import models

# Create your models here.
class PlayerProfile(models.Model):
    faceit_url = models.URLField(blank=True, verbose_name='Ссылка на Faceit')
    nickname = models.CharField(max_length=15, verbose_name='Ник игрока')
    elo_points = models.IntegerField(default=0, verbose_name='количество elo')
    lvl_faceit = models.IntegerField(default=0, verbose_name='lvl Faceit')
    
    
    def __str__(self):
        return self.nickname



class MapStats(models.Model):
    player = models.ForeignKey(PlayerProfile, on_delete=models.CASCADE, related_name='maps')
    name = models.CharField(max_length=50, verbose_name='Название карты')
    matches = models.IntegerField(default=0, verbose_name='Матчей сыграно')
    winrate = models.FloatField(default=0.0, verbose_name='Процент побед')
    kd_ratio = models.FloatField(default=0.0, verbose_name='Средний K/D')

    def __str__(self):
        return f'{self.player.nickname} - {self.name}'