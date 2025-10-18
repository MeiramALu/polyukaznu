from django.shortcuts import render
from .models import News, Statistic, Partner, TeamMember, Testimonial, GalleryImage

def index(request):
    context = {
        'latest_news': News.objects.all()[:6],
        'statistics': Statistic.objects.all(),
        'partners': Partner.objects.all(),
        'team_members': TeamMember.objects.all(),
        'testimonials': Testimonial.objects.all(),
        'gallery_images': GalleryImage.objects.all(),
    }
    return render(request, 'pages/index.html', context)

def about(request):
    return render(request, 'pages/about.html')

def contacts(request):
    return render(request, 'pages/contacts.html')

