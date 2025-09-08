from django.db import models

# Create your models here.
class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=100)
    details = models.TextField()
    tag = models.ManyToManyField(Tag, related_name="posts")
    # link = models.URLField()
     
    def __str__(self):
        return f'{self.title}'


class PostImage(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(
        upload_to="media/"    
    )

    def __str__(self):
        return f"{self.post.title} Image"