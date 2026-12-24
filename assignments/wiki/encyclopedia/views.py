from django.shortcuts import render
from django.urls import reverse
from . import util
from django import forms
from django.http import HttpResponseRedirect

class NewSearchForm(forms.Form):
    query = forms.CharField(label='New Query')


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def search(request):
    if request.method == "GET":
        form = NewSearchForm(request.GET) #create a form instance
        if form.is_valid():
            query = form.cleaned_data["q"]
            get_entry = util.get_entry(query)
            return HttpResponseRedirect(reverse("entries:" + get_entry))
        else:
            return render(request, "encyclopedia/index.html",{
                "form": NewSearchForm()
            })