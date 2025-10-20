from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Question,Result

def home(request):
    return render(request,'home.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm = request.POST.get('confirm', '')

        # Check all fields
        if not all([username, email, password, confirm]):
            messages.error(request, "All fields are required")
            return render(request, 'register.html')

        # Password length check
        if len(password) != 8:
            messages.error(request, "Password must be exactly 8 characters long")
            return render(request, 'register.html')

        # Password match check
        if password != confirm:
            messages.error(request, "Passwords do not match")
            return render(request, 'register.html')

        try:
            user = User.objects.create_user(username=username, password=password, email=email)
            user.save()
            messages.success(request, "Registration successful! Please login.")
            return redirect('login')
        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")
            return render(request, 'register.html')

    return render(request, 'register.html')

def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        
        if not username or not password:
            messages.error(request, "Please provide both username and password")
            return render(request, 'login.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('quiz')
        else:
            messages.error(request, "Invalid username or password")
    
    return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('home')




@login_required(login_url='login')
def quiz_view(request):
    if request.method == "POST":
        questions = Question.objects.all()
        score = 0
        total = questions.count()

        for q in questions:
            selected = request.POST.get(f'question{q.id}')
            if selected and selected.strip() == q.correct_answer.strip():
                score += 1

        # Save the current user's result
        current_result = Result.objects.create(user=request.user, score=score, total=total)

        # Only fetch current user's results
        user_results = Result.objects.filter(user=request.user).order_by('-date')

        context = {
            'score': score,
            'total': total,
            'result': current_result, 
            'results': user_results,
        }
        return render(request, 'result.html', context)
    else:
        questions = Question.objects.all()
        return render(request, 'quiz.html', {'questions': questions})



def my_results(request):
    
    # All users' results for leaderboard
    all_results = Result.objects.select_related('user').order_by('-score')
    
    return render(request, 'my_results.html', {
        'all_results': all_results
    })

