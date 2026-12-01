from django.contrib import admin
from functools import partial, partialmethod
from .models import MapStats, PlayerProfile

# Register your models here.
class MapStatsInline(admin.TabularInline):
    model = MapStats
    extra = 7
    def get_formset(self, request, obj=None, **kwargs):
        initial = [{'name': 'Mirage'}, 
                   {'name': 'Inferno'}, 
                   {'name': 'Nuke'}, 
                   {'name': 'Anubis'}, 
                   {'name': 'Ancient'}, 
                   {'name': 'Dust2'}, 
                   {'name': 'Cache'}
                   ] 

        formset = super().get_formset(request, obj, **kwargs)

        if obj is None:
            formset.__init__ = partialmethod(formset.__init__, initial=initial)
        return formset


class PlayerProfileAdmin(admin.ModelAdmin):
    inlines = [MapStatsInline]

admin.site.register(MapStats)

admin.site.register(PlayerProfile, PlayerProfileAdmin)