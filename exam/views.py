from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import View
from .models import Exam, Question, UserResault
from django.shortcuts import get_object_or_404


class ExamView(View):

    def get(self, request, slug=None):
        if slug:
            # Logic to retrieve and display a specific exam by slug
            exam = get_object_or_404(Exam, slug=slug)
            return render(request, 'exam/exam.html', {'exam': exam})
        else:
            exams = Exam.objects.all()
            return render(request, 'exam/exam_list.html', {'exams': exams})
      
    
    #handling answers
    def post(self, request,*args, **kwargs):
        mutabel = request.POST.copy()
        exam_id = mutabel.get("exam")
        user = request.user
        # Remove CSRF token and exam from the mutable dictionary
        mutabel.pop("csrfmiddlewaretoken")
        mutabel.pop("exam")

        questions = Question.objects.filter(exam__id=exam_id) # to reduce query count

        #handling userInput
        if not questions:
            return HttpResponse("No questions found for this exam.")
        if len(questions) != len(mutabel):
            return HttpResponse("Not all questions answered.")
        if not exam_id:
            return HttpResponse("Exam not specified.")
        
        wrong_answers = []
        
        for key, value in mutabel.items():
            question = questions.get(id=key)
            user_answer = None

            # Determine the user's answer based on the value
            if value in ["1", "2", "3", "4"]:
                match value:
                    case "1":
                        user_answer = question.option_1
                    case "2":
                        user_answer = question.option_2
                    case "3":
                        user_answer = question.option_3
                    case "4":
                        user_answer = question.option_4
            else:
                return HttpResponse("Invalid answer provided.")
            
            if question.correct_option != value:
                
                # get text of the correct option
                # this is a bit redundant but it makes the code more readable
                correct_option = None
                match question.correct_option:
                    case "1":
                        correct_option = question.option_1
                    case "2":
                        correct_option = question.option_2
                    case "3":
                        correct_option = question.option_3
                    case "4":
                        correct_option = question.option_4

                wrong_answers.append({
                    'question': question,
                    'user_answer': user_answer,
                    'correct_answer': correct_option
                })


        context = {
            'wrong_answers': wrong_answers,
            'is_failed': len(wrong_answers) > 4,
            'previous_resaults': None,
        }

        if user.is_authenticated:
            # Save the user's results
            user_result, created = UserResault.objects.get_or_create(user=user, exam_id=exam_id)
            
            if created:
                user_result.wrong_count = len(wrong_answers)

            else:   
            # Update the user's result with the number of wrong answers
                context['previous_resaults'] = user_result.wrong_count
                user_result.wrong_count = len(wrong_answers) if len(wrong_answers) < user_result.wrong_count else user_result.wrong_count
            
            if not user_result.passed:
                # If the user has not passed yet, update the passed status
                # based on the number of wrong answers
                user_result.passed = len(wrong_answers) <= 4

            user_result.save()

        # len(wrong_answers) > 4 means user failed
        if len(wrong_answers) > 4:
            exam = get_object_or_404(Exam, id=exam_id)
            exam.tested_count += 1

        # len(wrong_answers) <= 4 means user passed    
        if len(wrong_answers) <= 4:
            exam = get_object_or_404(Exam, id=exam_id)
            exam.passed_count += 1
 
        exam.tested_count += 1
        exam.save()
        return render(request, 'exam/exam_submit.html', context=context)
