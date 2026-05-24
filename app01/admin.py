from django.contrib import admin

from .models import Welcome, Banners, Notice, Category, Post, PostImage

admin.site.register(Welcome)
admin.site.register(Banners)
admin.site.register(Notice)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'order', 'create_time']
    list_editable = ['order']


class PostImageInline(admin.TabularInline):
    model = PostImage
    extra = 1


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'category', 'status', 'create_time', 'is_delete']
    list_filter = ['status', 'category', 'is_delete']
    search_fields = ['title', 'description']
    list_editable = ['status', 'is_delete']
    inlines = [PostImageInline]


@admin.register(PostImage)
class PostImageAdmin(admin.ModelAdmin):
    list_display = ['post', 'image', 'order', 'create_time']