from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class PostModel(BaseModel):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='posts/')

    def __str__(self):
        return self.title
