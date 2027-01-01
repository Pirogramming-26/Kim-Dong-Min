from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import DevTool, Idea, IdeaStar
from .forms import DevToolForm, IdeaForm
from django.db.models import Count, F
from django.http import JsonResponse


def idea_list(request):
    sort = request.GET.get('sort', 'latest')

    ideas = Idea.objects.annotate(star_count=Count('stars'))

    if sort == 'stars':
        ideas = ideas.order_by('-star_count', '-created_at')
    elif sort == 'name':
        ideas = ideas.order_by('title')
    elif sort == 'registered':
        ideas = ideas.order_by('created_at')
    else:
        sort = 'latest'
        ideas = ideas.order_by('-created_at')

    return render(request, 'ideas/idea_list.html', {
        'ideas': ideas,
        'sort': sort,
        'starred_ids': get_starred_ids(request.user)
    })


def devtool_list(request):
    devtools = DevTool.objects.all()

    return render(request, 'ideas/devtool_list.html', {
        'devtools': devtools
    })

def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)

    return render(request, 'ideas/devtool_detail.html', {
        'devtool': devtool
    })

@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)

        if form.is_valid():
            devtool = form.save()
            return redirect('ideas:devtool_detail', pk=devtool.pk)
    else:
        form = DevToolForm()

    return render(request, 'ideas/devtool_form.html', {
        'form': form
    })


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)

    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)

        if form.is_valid():
            form.save()
            return redirect('ideas:devtool_detail', pk=pk)
    else:
        form = DevToolForm(instance=devtool)

    return render(request, 'ideas/devtool_form.html', {
        'form': form,
        'devtool': devtool
    })




@login_required
@require_POST
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    devtool.delete()
    return redirect('ideas:devtool_list')

def idea_detail(request, pk):
    idea = get_object_or_404(
        Idea.objects.annotate(star_count=Count('stars')),
        pk=pk
    )

    return render(request, 'ideas/idea_detail.html', {
        'idea': idea,
        'starred_ids': get_starred_ids(request.user)
    })

@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)

        if form.is_valid():
            idea = form.save()
            return redirect('ideas:idea_detail', pk=idea.pk)
    else:
        form = IdeaForm()

    return render(request, 'ideas/idea_form.html', {
        'form': form
    })


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)

        if form.is_valid():
            form.save()
            return redirect('ideas:idea_detail', pk=pk)
    else:
        form = IdeaForm(instance=idea)

    return render(request, 'ideas/idea_form.html', {
        'form': form,
        'idea': idea
    })


@login_required
@require_POST
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    idea.delete()

    return redirect('ideas:idea_list')

def get_starred_ids(user):
    if user.is_authenticated:
        return list(
            IdeaStar.objects.filter(user=user)
            .values_list('idea_id', flat=True)
        )
    return []


@login_required
@require_POST
def toggle_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    star, created = IdeaStar.objects.get_or_create(
        user=request.user,
        idea=idea
    )

    if not created:
        star.delete()

    return JsonResponse({
        'starred': created,
        'star_count': idea.stars.count()
    })

@login_required
@require_POST
def update_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    action = request.POST.get('action')

    if action == 'plus':
        change = 1
    elif action == 'minus':
        change = -1
    else:
        return JsonResponse({'error': '잘못된 요청'}, status=400)

    Idea.objects.filter(pk=idea.pk).update(
        interest=F('interest') + change
    )

    idea.refresh_from_db()

    return JsonResponse({
        'interest': idea.interest
    })