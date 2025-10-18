from django.shortcuts import render

def index(request):
    context = {
        'title': 'Главная страница',
        'content': 'Добро пожаловать на наш сайт!'
    }
    return render(request, 'index.html', context)

def about(request):
    context = {
        'title': 'О нас',
        'content': 'Здесь вы можете узнать больше о нашем проекте.'
    }
    return render(request, 'about.html', context)

def contacts(request):
    context = {
        'title': 'Контакты',
        'content': 'Свяжитесь с нами, используя информацию ниже.'
    }
    return render(request, 'contacts.html', context)