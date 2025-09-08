from django.contrib import admin
from .models import Tag, Post, PostImage

# Register your models here.
class PostImageInline(admin.TabularInline):
    model = PostImage
    extra = 1

class PostAdmin(admin.ModelAdmin):
    list_display = ("title",)
    inlines = [PostImageInline]
    search_fields = ("title",)
    list_filter = ("tag",)


class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

# Register the Tables    
admin.site.register(Tag, TagAdmin)
admin.site.register(Post, PostAdmin)
admin.site.register(PostImage)
