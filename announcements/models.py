from django.db import models
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Announcement(models.Model):
    STATUS = [("draft", "Draft"), ("published", "Published"), ("archived", "Archived")]

    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to="announcements/", blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    status = models.CharField(max_length=10, choices=STATUS, default="draft")
    featured = models.BooleanField(default=False)
    start_date = models.DateField(default=timezone.now)
    end_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=30, blank=True)
    whatsapp = models.CharField(
        max_length=20, blank=True,
        help_text="International format, digits only, e.g. 261341234567",
    )
    apply_url = models.URLField(blank=True, help_text="External application link (optional)")
    contact_note = models.CharField(
        max_length=200, blank=True,
        help_text="e.g. 'Send your CV before March 30'",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def expires_soon(self):
        if not self.end_date:
            return False
        return 0 <= (self.end_date - timezone.now().date()).days <= 3

    @property
    def gallery_urls(self):
        urls = []
        if self.image:
            urls.append(self.image.url)
        urls += [i.image.url for i in self.images.all()]
        return urls

    @property
    def cover(self):
        urls = self.gallery_urls
        return urls[0] if urls else None


class AnnouncementImage(models.Model):
    announcement = models.ForeignKey(
        Announcement, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="announcements/gallery/")
    caption = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return f"Image for {self.announcement}"


class Inquiry(models.Model):
    announcement = models.ForeignKey(
        Announcement, on_delete=models.CASCADE, related_name="inquiries"
    )
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "inquiries"

    def __str__(self):
        return f"{self.name} → {self.announcement}"