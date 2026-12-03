from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .forms import InquiryForm
from django.db.models import Q
from django.utils import timezone
from .models import Announcement, Category


def published():
    today = timezone.now().date()
    return (
        Announcement.objects
        .filter(status="published", start_date__lte=today)
        .exclude(end_date__lt=today)
        .select_related("category")
        .prefetch_related("images")
    )


def home(request):
    featured = published().filter(featured=True)[:3]
    latest = published()[:6]
    return render(request, "announcements/home.html", {
        "featured": featured,
        "latest": latest,
        "categories": Category.objects.all(),
        "total": published().count(),
    })


def announcement_list(request):
    qs = published()
    category = request.GET.get("category")
    query = request.GET.get("q")
    if category:
        qs = qs.filter(category__id=category)
    if query:
        qs = qs.filter(Q(title__icontains=query) | Q(description__icontains=query))
    return render(request, "announcements/list.html", {
        "announcements": qs,
        "categories": Category.objects.all(),
        "selected": category,
        "q": query or "",
    })


def announcement_detail(request, pk):
    item = get_object_or_404(published(), pk=pk)
    if request.method == "POST":
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.announcement = item
            inquiry.save()
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect("detail", pk=item.pk)
    else:
        form = InquiryForm()
    return render(request, "announcements/detail.html", {"item": item, "form": form})