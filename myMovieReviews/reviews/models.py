from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('SF', 'SF'),
        ('Romance', 'Romance'),
    ]

    title = models.CharField(max_length=200)
    release_year = models.PositiveIntegerField()
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    actors = models.CharField(max_length=200)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    rating = models.FloatField()
    runtime = models.PositiveIntegerField()
    content = models.TextField()

    def __str__(self):
        return self.title