from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class MedicationEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="medication_entries")
    medication_name = models.CharField(max_length=200)
    taken_at = models.DateTimeField()
    dose = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.medication_name} - {self.taken_at}"


class MoodEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mood_entries")
    date = models.DateField()
    mood_rating = models.IntegerField()
    energy_level = models.IntegerField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.date}"


class ActivityEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="activity_entries")
    date = models.DateField()
    activity_name = models.CharField(max_length=200)
    duration_minutes = models.IntegerField(default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.activity_name} - {self.date}"


class DiaryEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="diary_entries")
    date = models.DateField()
    title = models.CharField(max_length=200, blank=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user} - {self.date} - {self.title or 'Untitled entry'}"
