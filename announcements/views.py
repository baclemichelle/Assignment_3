from django.shortcuts import render
from django.http import Http404

announcements_data = [
    {'id': 1, 'title': 'Welcome to My Site', 'content': 'This is the first announcement with more details about the project.'},
    {'id': 2, 'title': 'New Features Coming', 'content': 'We are adding new features soon! Stay tuned for more updates and improvements.'},
]
def home(request):
    return render(request, 'announcements/home.html')


def announcement_list(request):
    return render(request, 'announcements/list.html', {'announcements': announcements_data})


def announcement_detail(request, id):
    announcement = next((a for a in announcements_data if a['id'] == id), None)
    if not announcement:
        raise Http404("Announcement not found")
    return render(request, 'announcements/detail.html', {'announcement': announcement})
