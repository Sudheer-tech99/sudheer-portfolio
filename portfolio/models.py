
from pathlib import Path
from uuid import uuid4

from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils.text import slugify


def project_image_path(instance, filename):
    suffix = Path(filename).suffix.lower()
    return f"projects/{uuid4().hex}{suffix}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Education(models.Model):
    class Level(models.TextChoices):
        BTECH = "btech", "B.Tech"
        INTERMEDIATE = "intermediate", "Intermediate"
        CLASS_X = "class_x", "10th / Class X"

    level = models.CharField(max_length=20, choices=Level.choices, unique=True)
    qualification = models.CharField(max_length=140)
    institution = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=140, blank=True)
    start_year = models.PositiveSmallIntegerField(null=True, blank=True)
    end_year = models.PositiveSmallIntegerField(null=True, blank=True)
    result = models.CharField(max_length=40, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ("order", "-end_year", "id")
        verbose_name_plural = "education"

    def __str__(self):
        return f"{self.qualification} - {self.institution}"


class SkillCategory(models.Model):
    name = models.CharField(max_length=80, unique=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ("order", "name")
        verbose_name_plural = "skill categories"

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=80)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ("order", "name")
        constraints = [models.UniqueConstraint(fields=("category", "name"), name="unique_skill_in_category")]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    summary = models.CharField(max_length=260)
    description = models.TextField()
    project_date = models.DateField(null=True, blank=True)
    technologies = models.JSONField(default=list, blank=True)
    role = models.CharField(max_length=140, blank=True)
    cover_image = models.ImageField(
        upload_to=project_image_path,
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    github_url = models.URLField(max_length=300, blank=True)
    live_url = models.URLField(max_length=300, blank=True)
    is_published = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("order", "-project_date", "-created_at")

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:170] or "project"
            candidate = base
            suffix = 2
            while Project.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base}-{suffix}"
                suffix += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(
        upload_to=project_image_path,
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    alt_text = models.CharField(max_length=180)
    caption = models.CharField(max_length=180, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ("order", "id")

    def __str__(self):
        return self.caption or self.alt_text
