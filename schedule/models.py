from django.db import models

class TrainingSession(models.Model):
    DAYS_OF_WEEK = [
        ('MON', 'Понедельник'),
        ('TUE', 'Вторник'),
        ('WED', 'Среда'),
        ('THU', 'Четверг'),
        ('FRI', 'Пятница'),
        ('SAT', 'Суббота'),
        ('SUN', 'Воскресенье'),
    ]

    title = models.CharField(max_length=100, verbose_name="Название")
    instructor = models.CharField(max_length=100, verbose_name="Тренер")
    day_of_week = models.CharField(max_length=3, choices=DAYS_OF_WEEK, verbose_name="День недели")
    start_time = models.TimeField(verbose_name="Время начала")
    end_time = models.TimeField(verbose_name="Время окончания")
    description = models.TextField(blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = "Тренировка"
        verbose_name_plural = "Тренировки"
        ordering = ['start_time']

    def __str__(self):
        return f"{self.title} ({self.get_day_of_week_display()} {self.start_time.strftime('%H:%M')})"
