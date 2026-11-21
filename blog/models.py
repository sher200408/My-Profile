
from django.db import models
from django.utils.text import slugify


# Create your models here.
class Post(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200,blank=True )
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.name




class Projects(models.Model):

    CATEGORY_CHOIES=[
        ('foodproject','Food Project'),
        ('landing', 'Landing page'),
        ('ecommerce', 'E-commerce')
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True,blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='static/images/')
    tools = models.ManyToManyField('Tool', blank=True)
    category = models.CharField(max_length=20,choices=CATEGORY_CHOIES)
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Tool(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
