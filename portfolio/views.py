
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail
from .models import ContactMessage, Education, Project, SkillCategory
import logging

logger = logging.getLogger(__name__)


def index(request):
    return redirect("home")


def home(request):
    context = {
        "projects": Project.objects.filter(is_published=True).prefetch_related("images"),
        "education": Education.objects.all(),
        "skill_categories": SkillCategory.objects.prefetch_related("skills"),
    }
    return render(request, "home.html", context)


def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.prefetch_related("images"), slug=slug, is_published=True
    )
    return render(
        request,
        "project_detail.html",
        {"project": project, "cover_image_url": request.build_absolute_uri(project.cover_image.url)},
    )


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and subject and message:
            # Save the contact message
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )

            try:
                # Send email notification
                sent = send_mail(
                    subject=f"Portfolio contact: {subject}",
                    message=(
                        f"Name: {name}\n"
                        f"Email: {email}\n"
                        f"Subject: {subject}\n"
                        f"Message:\n{message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=False,
                )

                if sent == 1:
                    messages.success(
                        request,
                        "Your message was sent successfully!"
                    )
                else:
                    messages.error(
                        request,
                        "Your message was saved, but email sending failed."
                    )

            except Exception:
                logger.exception("Contact email failed")
                messages.error(
                    request,
                    "Your message was saved, but email sending failed."
                )

        else:
            messages.error(request, "Please fill in all fields.")

        return redirect("home")

    return redirect("home")
