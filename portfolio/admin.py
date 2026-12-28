

from django.contrib import admin
from .models import ContactMessage, Education, Project, ProjectImage, Skill, SkillCategory


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject", "message")
    list_filter = ("created_at",)
    ordering = ("-created_at",)


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    fields = ("image", "static_path", "alt_text", "caption", "order")
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "project_date", "is_published", "order", "updated_at")
    list_filter = ("is_published", "project_date")
    search_fields = ("title", "summary", "description", "technologies")
    fields = (
        "title", "slug", "summary", "description", "project_date", "technologies", "role",
        "cover_image", "cover_static_path", "github_url", "live_url", "is_published", "order",
    )
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("order", "-project_date")
    inlines = (ProjectImageInline,)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "level", "start_year", "end_year", "order")
    list_filter = ("level",)
    search_fields = ("qualification", "institution", "field_of_study")
    ordering = ("order", "-end_year")


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "order")
    ordering = ("order", "name")
    inlines = (SkillInline,)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "order")
    list_filter = ("category",)
    search_fields = ("name",)

