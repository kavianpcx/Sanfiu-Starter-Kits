from functools import lru_cache

from django.contrib.staticfiles import finders
from django.templatetags.static import static


@lru_cache(maxsize=512)
def bundled_image(slug):
    path = f"demo/{slug}.webp"
    return static(path) if finders.find(path) else ""
