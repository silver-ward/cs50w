from django.shortcuts import render
from django import forms
from django.http import HttpResponseRedirect
from django.urls import reverse

class NewTaskForm(forms.Form):
    task = forms.CharField(label='New Task')
    #priority = forms.IntegerField(label='Priority', min_value=1, max_value=5)

# Create your views here.
def index(request):
    if "tasks" not in request.session:
        request.session["tasks"] = [] #python manage.py migrate
    return render(request, 'tasks/index.html', {
        'tasks': request.session["tasks"]
    })

def add(request):
    if request.method == 'POST':
        form = NewTaskForm(request.POST) #create a form instance
        if form.is_valid():
            task = form.cleaned_data["task"] #assign the form's "task" field (defined in NewTaskForm) to variable "task"
            request.session["tasks"] += [task] #or .append(task) #then append it to the tasks list
            return HttpResponseRedirect(reverse("tasks:index")) # redirects user by telling django to reverse engineer whatever is the url for tasks:index
        else:
            return render(request, 'tasks/add.html', {
                "form": form #return the very same form, so the user can adjust it
            })
    return render(request, 'tasks/add.html',{ #if user just got to the page, not submitting a form, just return them a blank add page.
        "form": NewTaskForm()
    })