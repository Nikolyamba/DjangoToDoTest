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

        if (
            datetime.timedelta(hours=23, minutes=59) <= delta <= datetime.timedelta(days=1)
            and not task.notified_day_before
        ):
            print(f'Задача "{task.title}" должна быть выполнена завтра')
            task.notified_day_before = True
            task.save(update_fields=["notified_day_before"])

        elif (
            datetime.timedelta(minutes=59) <= delta <= datetime.timedelta(hours=1)
            and not task.notified_hour_before
        ):
            print(f'Задача "{task.title}" должна быть выполнена через час')
            task.notified_hour_before = True
            task.save(update_fields=["notified_hour_before"])

        elif (
            datetime.timedelta(seconds=0) <= delta <= datetime.timedelta(minutes=1)
            and not task.notified_now
        ):
            print(f'Задачу "{task.title}" необходимо выполнить сейчас')
            task.notified_now = True
            task.save(update_fields=["notified_now"])

