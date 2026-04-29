from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
import subprocess
import os
from groq import Groq


def get_ai_explanation(code, output, error):
    client = Groq(api_key="GROK_API_KEY")

    prompt = f"""
You are an AI Python coding mentor.

User code:
{code}

Program output:
{output}

Program error:
{error}

IMPORTANT RULES:
- If there is NO error, DO NOT say the code is wrong.
- Only explain the logic clearly.
- If code is correct, confirm it is correct.
- If there is an error, explain mistake and fix it.

Provide:
1. What the code does
2. Whether it is correct or not
3. If error → explain and fix
4. One short learning tip
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content

def index(request):
    return render(request, 'index.html')


def login(request):
    message = ""

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('/dashboard/')
        else:
            message = "Invalid username or password"

    return render(request, 'login.html', {'message': message})


def signup(request):
    message = ""

    if request.method == 'POST':
        fullname = request.POST['fullname']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if User.objects.filter(username=username).exists():
            message = "Username already exists"

        elif password != confirm_password:
            message = "Passwords do not match"

        else:
            User.objects.create_user(
                first_name=fullname,
                email=email,
                username=username,
                password=password
            )
            return redirect('/login/')

    return render(request, 'signup.html', {'message': message})


@login_required(login_url='/login/')
def dashboard(request):

    message = ""
    output = ""
    explanation = ""
    code = ""

    if request.method == "POST":
        code = request.POST.get("code", "")

        if not code.strip():
            message = "Please enter Python code."

        else:
            try:
                with open("temp.py", "w", encoding="utf-8") as file:
                    file.write(code)

                result = subprocess.run(
                    ["python", "temp.py"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

                output = result.stdout
                error = result.stderr

                if error:
                    message = "Execution Failed ❌"
                else:
                    message = "Execution Successful ✅"

                explanation = get_ai_explanation(code, output, error)

            except subprocess.TimeoutExpired:
                message = "Execution Timeout ❌"
                output = "Your code took too long to run."
                explanation = "Your program may contain an infinite loop or long-running process."

            except Exception as e:
                message = "Execution Failed ❌"
                output = str(e)
                explanation = "Unexpected error occurred while running the code."

    return render(request, 'dashboard.html', {
        'message': message,
        'output': output,
        'explanation': explanation,
        'code': code
    })
def forgot(request):
    return render(request, 'forgot.html')


def editor(request):
    return render(request, 'editor.html')


def debug(request):
    return render(request, 'debug.html')


def community(request):
    return render(request, 'community.html')


def profile(request):
    return render(request, 'profile.html')


def admin_panel(request):
    return render(request, 'admin.html')


def user_logout(request):
    logout(request)
    return redirect('/')