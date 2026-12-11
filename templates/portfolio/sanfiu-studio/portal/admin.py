from django.contrib import admin
from .models import Entry, Response

@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_published", "position")
    list_filter = ("is_published", "category")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ("email", "name", "created")
    search_fields = ("email", "name")
    readonly_fields = ("email", "name", "message", "created", "user")

    def has_add_permission(self, request):
        return False
