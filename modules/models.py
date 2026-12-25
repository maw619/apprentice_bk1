from datetime import timedelta

from django.db import models


class CourseModule(models.Model):
    number = models.PositiveIntegerField(unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"Module {self.number}: {self.title}"


class Lesson(models.Model):
    module = models.ForeignKey(CourseModule, on_delete=models.CASCADE, related_name='lessons')
    number = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    spotlight_html = models.TextField(blank=True)
    summary_html = models.TextField(blank=True)

    class Meta:
        ordering = ['number']
        unique_together = ['module', 'number']

    def __str__(self):
        return f"Lesson {self.number}: {self.title}"


class Question(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='questions')
    number = models.PositiveIntegerField()
    text = models.TextField()
    options = models.JSONField()
    correct_answer = models.PositiveSmallIntegerField()
    explanation = models.TextField(blank=True)
    image_filename = models.CharField(max_length=200, blank=True)
    # Drag-and-drop questions: [{'text': ..., 'answer': <index into options>}, ...].
    # When set, options holds the draggable labels and correct_answer is unused.
    drag_items = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"Q{self.number}: {self.text[:60]}"


class SpotlightNote(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='spotlight_notes')
    item_number = models.PositiveIntegerField()
    author = models.CharField(max_length=80, blank=True, default='')
    content = models.TextField()
    image_data = models.TextField(blank=True)
    video_url = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        who = self.author or 'Anonymous'
        return f"{who} on Lesson {self.lesson.number} item {self.item_number}: {self.content[:40]}"


class HomeworkSession(models.Model):
    """One class session's online-lesson homework (shown on the Homework tab)."""
    number = models.PositiveIntegerField(unique=True)
    start_date = models.DateField()
    start_tentative = models.BooleanField(default=False)
    # Null when the session has no homework deadline (e.g. a test-only session).
    due_date = models.DateField(null=True, blank=True)
    due_tentative = models.BooleanField(default=False)
    note = models.TextField(blank=True)

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f"Session {self.number} ({self.start_date})"

    @property
    def ends_on(self):
        """Last day this session is shown: the day before it's due, or its start day."""
        if self.due_date:
            return self.due_date - timedelta(days=1)
        return self.start_date


class HomeworkLesson(models.Model):
    session = models.ForeignKey(HomeworkSession, on_delete=models.CASCADE, related_name='lessons')
    order = models.PositiveIntegerField()
    course = models.CharField(max_length=120)
    lesson_number = models.PositiveIntegerField(null=True, blank=True)
    title = models.CharField(max_length=200)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.course} – Lesson {self.lesson_number}: {self.title}"
