from rest_framework import serializers

from todo.models import Category, Task

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'title')

class TaskSerializer(serializers.ModelSerializer):
    categories = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Category.objects.all(),
        required=False
    )

    class Meta:
        model = Task
        fields = ('id', 'title', 'description', 'due_date', 'completed', 'categories' 'created_at')

class TelegramLinkSerializer(serializers.Serializer):
    code = serializers.CharField()
    telegram_id = serializers.IntegerField()