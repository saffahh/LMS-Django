from django.shortcuts import render,redirect,get_object_or_404
from .models import CustomUser,Subject,Exam,ExamResult
from django.contrib.auth import authenticate, login
from django.utils import timezone
import random
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request,'home.html')


def register(request):
    if request.method=='POST':
        first_name=request.POST.get('f_name')
        last_name=request.POST.get('l_name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if not all([username,email,password]):
            context = {'error': 'Required fields are missing.'}
            return render(request, 'registration.html', context)
            
        else:
            user=CustomUser.objects.create_user(first_name=first_name,last_name=last_name,email=email,phone=phone,username=username,password=password)
            login(request, user)
            return redirect('index')
    else:
        return render(request,'registration.html')
        

def Login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('index') 
        else:
            context = {'error': 'Password and Username doesnt match'}
            return render(request, 'login.html', context)
    else:   
        return render(request,'login.html') 

# def Index(request):
#     return render(request,'index.html')


@login_required
def Index(request):
    # 1. Handle the Search Logic (Requirement 6)
    search_query = request.GET.get('result_id')
    search_result = None
    if search_query:
        # Look for the result by UUID
        search_result = ExamResult.objects.filter(result_uuid=search_query).first()

    # 2. Fetch all subjects to show in the grid (Requirement 1)
    subjects = Subject.objects.all()

    # 3. Pass everything to the template
    context = {
        'subjects': subjects,
        'search_result': search_result
    }
    return render(request, 'index.html', context)

@login_required
def exam_list(request, subject_id):
    # Req 2: Filter by current date
    subject = get_object_or_404(Subject, id=subject_id)
    now = timezone.now()
    exams = subject.exams.filter(start_date__lte=now, end_date__gte=now)
    return render(request, 'exam_list.html', {'subject': subject, 'exams': exams})

@login_required
def take_exam(request, exam_id):
    exam = get_object_or_404(Exam, id=exam_id)
    
    # Req 5: Randomize and limit questions
    all_qs = list(exam.questions.all())
    count = min(len(all_qs), exam.question_display_limit)
    selected_questions = random.sample(all_qs, count)

    if request.method == 'POST':
        score = 0
        for q in all_qs: # Check against all possible questions submitted
            ans = request.POST.get(f'q_{q.id}')
            if ans and int(ans) == q.correct_option:
                score += 1
        
        final_score = (score / count) * 100
        result = ExamResult.objects.create(user=request.user, exam=exam, score=final_score)
        return render(request, 'result.html', {'result': result})

    return render(request, 'take_exam.html', {'exam': exam, 'questions': selected_questions})



# Create your views here.
