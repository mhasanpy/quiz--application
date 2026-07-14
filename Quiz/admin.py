from django.contrib import admin

from .models import ExamResult, QuesModel


@admin.register(QuesModel)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('id', 'question', 'ans')
    list_display_links = ('id', 'question')
    search_fields = ('question',)
    list_per_page = 25


@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'score', 'total_score', 'correct_answers', 'wrong_answers', 'time_taken', 'submitted_at')
    list_filter = ('submitted_at',)
    search_fields = ('user__username',)
    readonly_fields = ('user', 'score', 'total_score', 'correct_answers', 'wrong_answers', 'time_taken', 'submitted_at')
    list_per_page = 25
