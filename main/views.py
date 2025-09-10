from django.shortcuts import render, get_object_or_404
from .models import Post, Tag, PostImage   

# Create your views here.

def home(request):
    all_posts = Post.objects.all()
    all_tags = Tag.objects.all()
    return render(request, 'home.html', {'all_posts': all_posts, 'all_tags': all_tags})

def contact(request):
    return render(request, 'contact.html')

def post(request, id):
    posts = get_object_or_404(Post, pk=id)
    images = PostImage.objects.filter(post=posts)
    return render(request, 'post.html', {'post': posts, 'image': images}) 
