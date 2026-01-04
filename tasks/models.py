from django.db import models

class Task(models.Model):
    title = models.CharField("Заголовок", max_length=100)
    text = models.CharField("Текст задачи")
    start_date = models.DateField("Дата начала")
    end_date = models.DateField("Дата завершения")

    created_at = models.DateTimeField("Создано", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
