from django.shortcuts import render
from django.shortcuts import HttpResponse

# Create your views here.
def home(reqest):
    context = {
        'nickname': 'Zyuzya_ya',
        'lvl_faceit': 6,
        'elo': 1288,
        'first_map': 'oaoa',
        
    }
    return render(reqest, 'main/index.html', context)
