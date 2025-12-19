from django.contrib import admin

from todo.models import Task, Category, User, TelegramLinkCode
from todo.utils import generate_link_code


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'due_date', 'completed')
    list_filter = ('completed',)
    search_fields = ('title',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'user')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    actions = ["generate_telegram_code"]

    def generate_telegram_code(self, request, queryset):
        for user in queryset:
            TelegramLinkCode.objects.create(
                user=user,
                code=generate_link_code()
            )