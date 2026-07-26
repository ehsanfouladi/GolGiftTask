from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_IMAGE_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif",
}


def validate_image_size(file):
    if file.size > MAX_IMAGE_SIZE:
        raise ValidationError(
            _("Image size cannot exceed %(size)s MB."),
            params={"size": MAX_IMAGE_SIZE // (1024 * 1024)},
        )


def validate_image_type(file):
    content_type = getattr(file, "content_type", None)

    if content_type not in ALLOWED_IMAGE_TYPES:
        raise ValidationError(
            _("Only JPEG, PNG, WEBP and GIF images are allowed.")
        )


