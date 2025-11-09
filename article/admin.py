from django.contrib import admin
from .models import Article

# Register your models here.
class ArtcileAdmin(admin.ModelAdmin):
    
    list_display = ('title', 'created_at','views')
    search_fields = ('title', 'content')
    sortable_by = ('created_at', 'views')
    readonly_fields = ('views',)

    def get_readonly_fields(self, request, obj=None):
        if obj:  # editing an existing object
            return ('views',)
        return ()
    
    def save_model(self, request, obj, form, change):
        # If creating a new article, force views to 0
        if not change:  # creating
            obj.views = 0
        super().save_model(request, obj, form, change)

admin.site.register(Article, ArtcileAdmin)