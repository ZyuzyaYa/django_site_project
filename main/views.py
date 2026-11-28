from django.shortcuts import render
from django.shortcuts import HttpResponse
from .models import MapStats, PlayerProfile


# Create your views here.
def home(reqest):
    best_map_obj = MapStats.objects.order_by('-winrate').first()
    best_map_name = best_map_obj.name if best_map_obj else 'oaoa'

    profile = PlayerProfile.objects.last()


    context = {
        'nickname': profile.nickname if profile else 'unknow',
        'lvl_faceit': profile.lvl_faceit if profile else 0,
        'elo': profile.elo_points if profile else 0,
        'first_map': best_map_name,
        
    }
    return render(reqest, 'main/index.html', context)
