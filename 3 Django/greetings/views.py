from django.shortcuts import render
from .forms import NameForm

def index(request):
    greeting = ""
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            user = form.save()
            greeting = f"Привет, {user.name}!"
        else:
            greeting = "Пожалуйста, введите имя."
    else:
        form = NameForm()

    return render(request, 'greetings/index.html', {'form': form, 'greeting': greeting})