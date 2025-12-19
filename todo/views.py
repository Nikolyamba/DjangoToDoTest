from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from todo.models import Task, Category, TelegramLinkCode
from todo.serializers import TaskSerializer, CategorySerializer, TelegramLinkSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

class TelegramLinkView(APIView):
    def post(self, request):
        serializer = TelegramLinkSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        code = serializer.validated_data["code"]
        telegram_id = serializer.validated_data["telegram_id"]

        try:
            link = TelegramLinkCode.objects.select_related("user").get(
                code=code,
                is_used=False
            )
        except TelegramLinkCode.DoesNotExist:
            return Response(
                {"detail": "Недействительный или уже использован"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = link.user
        user.telegram_id = telegram_id
        user.save(update_fields=["telegram_id"])

        link.is_used = True
        link.save(update_fields=["is_used"])

        return Response({"detail": "Всё чёткоT"})