from django.contrib import admin
from .models import Category, Announcement, AnnouncementImage, Inquiry


class AnnouncementImageInline(admin.TabularInline):
    model = AnnouncementImage
    extra = 3


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "featured", "end_date")
    list_filter = ("status", "category", "featured")
    search_fields = ("title", "description")
    inlines = [AnnouncementImageInline]
    fieldsets = (
        (None, {"fields": ("title", "description", "category", "image")}),
        ("Publication", {"fields": ("status", "featured", "start_date", "end_date")}),
        ("Contact / How to apply", {
            "fields": ("contact_email", "contact_phone", "whatsapp", "apply_url", "contact_note"),
        }),
    )


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "announcement", "created_at", "handled")
    list_filter = ("handled", "announcement")
    search_fields = ("name", "email", "message")
    readonly_fields = ("announcement", "name", "email", "phone", "message", "created_at")


admin.site.register(Category)