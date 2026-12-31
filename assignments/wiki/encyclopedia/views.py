from django.shortcuts import redirect, render
from django.urls import reverse
from . import util
from django import forms
from django.http import HttpResponseRedirect
import markdown2

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    entry_content = util.get_entry(title)
    if entry_content:
        return render(request, "encyclopedia/entry.html", {
            "entry_title": title,
            "entry_content": markdown2.markdown(entry_content, safe_mode="escape")
        })
    else:
        return render(request, "encyclopedia/entry.html", {
            "entry_title": "",
            "entry_content": "We do not have such an entry yet."
        })

def search(request):
    query = request.GET.get("q", "")
    """
    request: the object Django passes to your view, describing what the browser asked for.
    .GET: a dictionary-like object holding the URL's query parameters, the part after ?.
    .get(...): the ordinary Python dictionary method for looking up a key.
    "q": the key, which matches name="q" on your input.
    "": the default returned if q is missing.
    You could also write request.GET["q"], but that raises an error when q is missing.
    """
    if query:
        if query in util.list_entries():
            return redirect("encyclopedia:entry", title=query)

        search_results = util.search_entry(query)
        return render(request, "encyclopedia/search.html", {
            "search_query": query,
            "search_results": search_results
        })
    return redirect("encyclopedia:index")

def new_entry(request):
    if request.method == 'POST':
        entry_title = request.POST.get("entry-title")
        entry_content = '# ' + entry_title + '\n\n' + request.POST.get("entry-content")
        if entry_title and entry_content:
            if util.get_entry(entry_title):
                return render(request, "encyclopedia/new-entry.html", {
                    "error_message": f"An entry with the title '{entry_title}' already exists."
                })
            util.save_entry(entry_title, entry_content)
            return HttpResponseRedirect(reverse("encyclopedia:index"))
    return render(request, "encyclopedia/new-entry.html")

def edit_entry(request, title):
    if util.get_entry(title):
        if request.method == 'POST':
            entry_content = '# ' + title + '\n\n' + request.POST.get("entry-content")
            util.save_entry(title, entry_content)
            return redirect("encyclopedia:entry", title=title)
            
        entry_content = util.get_entry(title)
        if title and entry_content:
            entry_content = "".join(entry_content.splitlines(keepends=True)[2:])
            return render(request, "encyclopedia/edit-entry.html", {
                "entry_title": title,
                "entry_content": entry_content
            })
    return render(request, "encyclopedia/index.html")