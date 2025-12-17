import datetime

from celery import shared_task
from django.utils import timezone

from todo.models import Task


@shared_task
def notify_due_tasks():
    now = timezone.now()

    tasks = Task.objects.filter(completed=False)

    for task in tasks:
        delta = task.due_date - now
        if datetime.timedelta(hours=23, minutes=59) <= delta <= datetime.timedelta(days=1):
            print(f'Задача "{task.title}" должна быть выполнена завтра')
        elif datetime.timedelta(minutes=59) <= delta <= datetime.timedelta(hours=1):
            print(f'Задача "{task.title}" должна быть выполнена через час')
        elif datetime.timedelta(seconds=0) <= delta <= datetime.timedelta(minutes=1):
            print(f'Задачу "{task.title}" необходимо выполнить сейчас')

