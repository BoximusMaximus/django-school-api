from django.db import models
from django.core import validators as val
from .validators import (
    validate_name_format, 
    validate_email_format, 
    validate_locker_num_format)

# Create your models here.
class Student(models.Model):
    name:str = models.CharField(
        validators=[validate_name_format],
        max_length=40,
        default="Name Uknown",
        null=False,
        blank=False
    )
    student_email:str = models.EmailField(
        validators=[validate_email_format],
        default="blank@blank.blank",
        unique=True,
        null=False,
        blank=False
    )
    personal_email:str = models.EmailField(
        default=None,
        unique=True,
        null=True,
        blank=True
    )
    locker_number:int = models.PositiveIntegerField(
        validators=[val.MinValueValidator(1),
                    val.MaxValueValidator(200)],
        default=110,
        unique=True,
        null=False,
        blank=False
    )
    locker_combination:str = models.CharField(
        validators=[validate_locker_num_format],
        default="00-00-00",
        null=False,
        blank=False
    )
    good_student:bool = models.BooleanField(
        default=True,
        null=False,
        blank=False
    )
    def __str__(self):
        return f"{self.name} - {self.student_email} - {self.locker_number}"
    
    def locker_reassignment(self, new_locker:int):
        self.locker_number = new_locker

    def student_status(self, new_status:bool):
        self.good_student = new_status

    
