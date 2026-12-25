from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from modules.models import CourseModule, Lesson

MODULE_NUMBER = 4
MODULE_TITLE = 'Conduit System Fabrication 1'

# Each lesson's spotlight is a hand-written study guide (HTML with inline SVG
# diagrams), relative to BASE_DIR. Add 'questions' handling here once quiz
# questions exist for this course; until then lessons have spotlights only.
LESSONS = [
    {'number': 1, 'title': 'Raceways and Conduit Systems',
     'spotlight_file': 'modules/spotlights/conduit_l1.html'},
    {'number': 2, 'title': 'Cutting and Threading Conduit',
     'spotlight_file': 'modules/spotlights/conduit_l2.html'},
    {'number': 3, 'title': 'Hand Bending 90° Bends',
     'spotlight_file': 'modules/spotlights/conduit_l3.html'},
    {'number': 4, 'title': 'Hand Bending Offsets and Kicks',
     'spotlight_file': 'modules/spotlights/conduit_l4.html'},
    {'number': 5, 'title': 'Hand Bending Saddles and Corner Offsets',
     'spotlight_file': 'modules/spotlights/conduit_l5.html'},
    {'number': 6, 'title': 'Underground Conduit Installation',
     'spotlight_file': 'modules/spotlights/conduit_l6.html'},
    {'number': 7, 'title': 'Resources',
     'spotlight_file': 'modules/spotlights/conduit_l7.html'},
]


class Command(BaseCommand):
    help = 'Load the Conduit System Fabrication 1 lessons and their study-guide spotlights'

    @transaction.atomic
    def handle(self, *args, **options):
        module, _ = CourseModule.objects.update_or_create(
            number=MODULE_NUMBER,
            defaults={
                'title': MODULE_TITLE,
                'description': '; '.join(
                    f"Lesson {l['number']}: {l['title']}" for l in LESSONS
                ),
            },
        )

        for spec in LESSONS:
            path = Path(settings.BASE_DIR) / spec['spotlight_file']
            if not path.exists():
                raise CommandError(f'Spotlight file not found at: {path}')
            Lesson.objects.update_or_create(
                module=module,
                number=spec['number'],
                defaults={
                    'title': spec['title'],
                    'spotlight_html': path.read_text(encoding='utf-8'),
                },
            )
            self.stdout.write(f"Lesson {spec['number']}: {spec['title']}")

        self.stdout.write(self.style.SUCCESS(f'Done! Loaded {len(LESSONS)} lessons into {module}.'))
