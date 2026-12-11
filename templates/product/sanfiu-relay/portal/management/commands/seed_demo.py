from django.core.management.base import BaseCommand
from portal.models import Entry

DEMO = [('release-board', 'Release board', 'Plan', 'See the next milestone, decision owners and unfinished work in one shared view.', '01 / Plan'), ('handoff-notes', 'Handoff notes', 'Align', 'Keep the what, why and next action together so a new teammate can pick up where you left off.', '02 / Align'), ('launch-checklist', 'Launch checklist', 'Ship', 'Create a repeatable checklist for the final rollout, from review to announcement and rollback readiness.', '03 / Ship')]
PARAGRAPHS = [['A release board should make the next decision obvious. Put the milestone at the top, then group work by owner and expose blockers instead of burying them in a long list.', 'The workspace shown on the homepage is an illustrative preview, not a live collaboration tool. Replace it with a screenshot of your own product if you are using this as a launch site.'], ['Write the summary for the person who will read it tomorrow. Put the decision in the first sentence, the reason underneath, and the unresolved question last.', 'Link to the underlying artifact instead of pasting a second copy: a release note, issue link or design file is easier to recover when there is one source of truth.'], ['Order the rollout so each step has a clear owner and finish condition. Write the rollback action in advance; it is easier to decide before a launch than during a problem.', 'A small group of reviewers can run the exact same checklist before the release window opens. Save a clean copy of the sequence for the next milestone.']]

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
