from django.core.management.base import BaseCommand
from portal.models import Entry

DEMO = [('courtyard-house', 'Courtyard House', 'Residential', 'A low-slung home organized around a sheltered garden. Clay, oak and warm stone carry the daylight into each room.', '2025 · Residential'), ('northlight-studio', 'Northlight Studio', 'Workplace', 'An old workshop becomes a workspace for makers, with a north-facing clerestory and flexible studios.', '2024 · Workplace'), ('the-reading-room', 'The Reading Room', 'Culture', 'A modest library extension gives the neighborhood a place to read, gather and linger.', '2024 · Culture')]
PARAGRAPHS = [['A north wall shields the main rooms from the road. Each opening negotiates between privacy and the long view, and the courtyard brings low winter sun into the working side of the house.', 'Stone and oiled oak were chosen for the surfaces people touch every day. Outside, a planted seam gives rain somewhere to pool before returning to the soil.'], ['The original trusses tell the story of the building, so we left them in place. A new clerestory gathers soft north light over the middle of the plan.', 'Sliding partitions let residents change the size of the studios without interrupting the shared floor. Worktables sit on wheels, with the most durable services offset to the perimeter.'], ['Rather than fill the library garden, the addition makes a narrow edge around it. A low row of windows lets seated readers see into the courtyard.', 'Timber shelving and recycled brick give the reading room a quieter sound than the entry. The largest table can be cleared for an after-school session or a neighborhood meeting.']]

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
