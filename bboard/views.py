# bboard/views.py - добавьте эти функции
from django.shortcuts import render, get_object_or_404
from .models import Bb, Rubric

def index(request):
    """Главная страница со всеми объявлениями"""
    bbs = Bb.objects.all().order_by('-published')[:50]  # Последние 50 объявлений
    rubrics = Rubric.objects.all()
    
    context = {
        'bbs': bbs,
        'rubrics': rubrics,
        'title': 'Все объявления',
    }
    return render(request, 'bboard/index.html', context)

def by_rubric(request, rubric_id):
    """Объявления по рубрике"""
    rubric = get_object_or_404(Rubric, pk=rubric_id)
    bbs = Bb.objects.filter(rubric=rubric).order_by('-published')
    rubrics = Rubric.objects.all()
    
    context = {
        'rubric': rubric,
        'bbs': bbs,
        'rubrics': rubrics,
        'title': f'Объявления в рубрике "{rubric.name}"',
    }
    return render(request, 'bboard/by_rubric.html', context)

def detail(request, bb_id):
    """Детальная страница объявления"""
    bb = get_object_or_404(Bb, pk=bb_id)
    rubrics = Rubric.objects.all()
    
    context = {
        'bb': bb,
        'rubrics': rubrics,
        'title': bb.title,
    }
    return render(request, 'bboard/detail.html', context)
