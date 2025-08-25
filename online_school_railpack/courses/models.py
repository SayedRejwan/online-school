from django.db import models
from django.conf import settings
from django.utils.text import slugify
class Department(models.Model):
    name=models.CharField(max_length=120, unique=True)
    slug=models.SlugField(max_length=140, unique=True, blank=True)
    def save(self,*a,**k):
        if not self.slug: self.slug=slugify(self.name)
        return super().save(*a,**k)
    def __str__(self): return self.name
class Course(models.Model):
    class Status(models.TextChoices): DRAFT='DRAFT','Draft'; PUBLISHED='PUBLISHED','Published'
    title=models.CharField(max_length=200)
    slug=models.SlugField(max_length=220, unique=True, blank=True)
    description=models.TextField()
    department=models.ForeignKey(Department, on_delete=models.PROTECT, related_name='courses')
    teacher=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='courses')
    price=models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status=models.CharField(max_length=12, choices=Status.choices, default=Status.DRAFT)
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    def save(self,*a,**k):
        if not self.slug:
            base=slugify(self.title); candidate=base; i=1
            while Course.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                i+=1; candidate=f"{base}-{i}"
            self.slug=candidate
        return super().save(*a,**k)
    def __str__(self): return self.title
