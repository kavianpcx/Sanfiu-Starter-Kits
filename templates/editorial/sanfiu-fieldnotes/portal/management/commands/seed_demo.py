from django.core.management.base import BaseCommand
from portal.models import Entry

DEMO = [('the-long-way-home', 'The Long Way Home', 'Journeys', 'A coastal walk, an unexpected ferry and the joy of leaving enough time for a detour.', 'Issue 01 · 1 min read'), ('borrowed-light', 'Borrowed Light', 'Culture', 'How a working harbor changes when residents turn an empty warehouse into a neighborhood gathering place.', 'Issue 01 · 1 min read'), ('after-the-rain', 'After the Rain', 'Outdoors', 'The landscape changes after the storm. Take a closer look at the small ways water reshapes a familiar trail.', 'Issue 01 · 1 min read')]
PARAGRAPHS = [['At the turnout above the harbor, the road becomes a footpath. The wind had folded the grass in one direction, and the old fence showed where a shortcut fell into the valley. We followed the coast far enough to catch the last ferry.', 'Crossing on the evening tide made the coast look like a different place. When we reached the village, there was still light in the bakery and just enough time to walk home without another plan.'], ['For years the warehouse opened only for trucks. The small windows were high on the seaward wall, and in winter its sloping concrete floor smelled faintly of rope.', 'When the neighborhood association took over, they cut a broad opening onto the harbor but kept the old timber doors. On Saturday mornings the light lands across the first row of stalls, and the sellers turn their tables toward it.'], ['A familiar trail is harder to read after rain. Gravel collects in the smallest depressions, the fir roots shine, and pools of water reveal which direction the hillside actually falls.', 'The storm had lifted the mud from one narrow crossing. Under it was a layer of pale stones that we had passed a dozen times without noticing. We stopped there to let the next hikers through, then stayed a minute longer.']]

class Command(BaseCommand):
    help = "Add sample entries without replacing existing edits."

    def handle(self, *args, **options):
        for index, (slug, title, category, description, meta) in enumerate(DEMO, start=1):
            Entry.objects.get_or_create(slug=slug, defaults={
                "title": title, "category": category, "description": description,
                "body": "\n\n".join(PARAGRAPHS[index - 1]), "meta": meta,
                "demo_art": f"demo/card-{index}.svg", "position": index, "is_published": True,
            })
        self.stdout.write(self.style.SUCCESS("Starter content is ready."))
