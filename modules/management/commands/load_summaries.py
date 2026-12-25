"""Load Lesson Summary pages into Lesson.summary_html.

Each summary is a Django template at
modules/templates/modules/summaries/module<M>_lesson<L>.html
(it may use {% load static %} for images in modules/static/modules/img/).
Lessons without a file are left unchanged. Re-run after editing a file:

    py manage.py load_summaries
"""
from django.core.management.base import BaseCommand
from django.template import TemplateDoesNotExist
from django.template.loader import render_to_string

from modules.models import Lesson


class Command(BaseCommand):
    help = 'Render lesson summary templates into Lesson.summary_html.'

    def handle(self, *args, **options):
        loaded = 0
        for lesson in Lesson.objects.select_related('module'):
            name = f'modules/summaries/module{lesson.module.number}_lesson{lesson.number}.html'
            try:
                html = render_to_string(name).strip()
            except TemplateDoesNotExist:
                continue
            lesson.summary_html = html
            lesson.save(update_fields=['summary_html'])
            loaded += 1
            self.stdout.write(f'Loaded {name}')
        self.stdout.write(self.style.SUCCESS(f'{loaded} lesson summary page(s) loaded.'))
