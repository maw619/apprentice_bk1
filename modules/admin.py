from django.contrib import admin
from .models import CourseModule, HomeworkLesson, HomeworkSession, Lesson, Question, SpotlightNote


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    fields = ['number', 'title']


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 0
    fields = ['number', 'text', 'correct_answer']


@admin.register(CourseModule)
class CourseModuleAdmin(admin.ModelAdmin):
    list_display = ['number', 'title', 'description']
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['module', 'number', 'title']
    list_filter = ['module']
    inlines = [QuestionInline]
    fields = ['module', 'number', 'title', 'spotlight_html', 'summary_html']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['lesson', 'number', 'text_preview', 'correct_answer']
    list_filter = ['lesson__module', 'lesson']
    search_fields = ['text']

    def text_preview(self, obj):
        return obj.text[:80]
    text_preview.short_description = 'Question'


@admin.register(SpotlightNote)
class SpotlightNoteAdmin(admin.ModelAdmin):
    list_display = ['lesson', 'item_number', 'author', 'content_preview', 'created_at']
    list_filter = ['lesson__module', 'lesson']
    search_fields = ['content', 'author']

    def content_preview(self, obj):
        return obj.content[:80]
    content_preview.short_description = 'Note'


class HomeworkLessonInline(admin.TabularInline):
    model = HomeworkLesson
    extra = 0
    fields = ['order', 'course', 'lesson_number', 'title']


@admin.register(HomeworkSession)
class HomeworkSessionAdmin(admin.ModelAdmin):
    list_display = ['number', 'start_date', 'due_date']
    inlines = [HomeworkLessonInline]
