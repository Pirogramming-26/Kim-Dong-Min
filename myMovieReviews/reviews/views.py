from django.shortcuts import render
from .models import Review, Director


def review_list(request):
    reviews = Review.objects.all()

    sort = request.GET.get('sort', 'title')
    genre = request.GET.get('genre', '')

    if genre:
        reviews = reviews.filter(genre=genre)

    if sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'runtime':
        reviews = reviews.order_by('runtime')
    else:
        reviews = reviews.order_by('title')

    poster_files = {
        1: 'inglourious_basterds.jpeg',
        2: 'lala_land.jpeg',
        3: 'whiplash.jpeg',
        4: 'the_favourite.jpeg',
        5: 'bugonia.jpeg',
    }

    for review in reviews:
        review.poster = poster_files.get(review.id)

    context = {
        'reviews': reviews,
        'sort': sort,
        'genre': genre,
        'genres': Review.GENRE_CHOICES,
    }

    return render(request, 'reviews/review_list.html', context)

def review_detail(request, review_id):
    review = Review.objects.get(id=review_id)

    hours = review.runtime // 60
    minutes = review.runtime % 60

    context = {
        'review': review,
        'hours': hours,
        'minutes': minutes,
    }

    return render(request, 'reviews/review_details.html', context)

def director_detail(request, director_id):
    director = Director.objects.get(id=director_id)
    reviews = director.reviews.all()

    context = {
        'director': director,
        'reviews': reviews,
    }

    return render(request, 'reviews/director_detail.html', context)