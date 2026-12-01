from django.shortcuts import render, get_object_or_404 
from django.shortcuts import HttpResponse
from .models import MapStats, PlayerProfile


# Create your views here.

def player_detail(request, pk):
    profile = get_object_or_404(PlayerProfile, id=pk)
    best_map_obj = profile.maps.order_by('-winrate').first()
    best_map_name = best_map_obj.name if best_map_obj else 'oaoa'

    context = {
        'faceit_url': profile.faceit_url,
        'nickname': profile.nickname,
        'lvl_faceit': profile.lvl_faceit,
        'elo': profile.elo_points,
        'first_map': best_map_name,
    }

    return render(request, 'main/player_detail.html', context)

def home(request):

    all_players = PlayerProfile.objects.all()
    
    context = {
        'players': all_players,
    }
    return render(request, 'main/index.html', context)
