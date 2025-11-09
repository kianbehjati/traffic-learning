from django.contrib import admin
from .models import Exam, Question,UserResault
from django.utils.crypto import get_random_string



class StackedInline(admin.StackedInline):
    model = Question
    extra = 0
    max_num = 30
    verbose_name = 'سوال'
    verbose_name_plural = 'سوالات'

class ExamAdmin(admin.ModelAdmin):
    inlines = [StackedInline]
    list_display = ('exam_number', 'tested_count', 'passed_count')
    search_fields = ('exam_number',)
    sortable_by = ('exam_number', 'tested_count', 'passed_count')
    readonly_fields = ('tested_count', 'passed_count','slug')

    def save_model(self, request, obj, form, change):
        # If creating a new exam, force tested_count and passed_count to 0
        if not change:  # creating
            obj.tested_count = 0
            obj.passed_count = 0
            obj.slug = str(obj.exam_number) + get_random_string(length=7, allowed_chars="123456789")
        return super().save_model(request, obj, form, change)

class QuestionAdmin(admin.ModelAdmin):
    list_display = ('__str__','exam', 'text')
    search_fields = ('exam__exam_number', 'text')
    sortable_by = ('exam', 'text')
    
admin.site.register(Exam, ExamAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(UserResault)
