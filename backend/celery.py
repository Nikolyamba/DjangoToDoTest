import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "DjangoToDoList.settings")

app = Celery("DjangoToDoList")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'notify-due-tasks-every-minute': {
        'task': 'todo.tasks.notify_due_tasks',
        'schedule': crontab(minute='*'),
    },
}