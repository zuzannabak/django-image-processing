from django.db import models

# Create your models here.
from django.db import models

class UploadedImage(models.Model):
    original_image = models.ImageField(upload_to='originals/')
    processed_image = models.ImageField(upload_to='processed/', blank=True, null=True)
  

    def __str__(self):
        return f"Image #{self.id}"
