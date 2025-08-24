
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)    # Student's name
    place = models.CharField(max_length=100)   # Student's place or city
    image = models.ImageField(upload_to="student_images/")  # Image stored in media/student_images/
    
    def __str__(self):
        return f"{self.name} from {self.place}"
