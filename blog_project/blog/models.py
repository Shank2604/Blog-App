from django.db import models

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
    )
    content = models.TextField()

    def __str__(self):
        return self.title[:100]
