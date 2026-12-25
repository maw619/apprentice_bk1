import re
from django.core.management.base import BaseCommand
from modules.models import Lesson

# Phrases that indicate an uncertain / unconfirmed answer
DISCLAIMER_RE = re.compile(
    r'not (confirmed|established) by (the|your|the supplied) practice quiz'
    r'|not established by the supplied practice quiz'
    r'|The exact .{0,120} is not (confirmed|established)'
    r'|Check the quiz instructions'
    r'|Check the course or instructor'
    r'|the course may discuss'
    r'|Exact labels may vary'
    r'|is not confirmed by'
    r'|exact .{0,80} is not confirmed'
    r'|exact .{0,80} is not established'
    r'|The exact rule for'
    r'|The exact scoring',
    re.IGNORECASE | re.DOTALL,
)

REPLACEMENT = "<p>Don't know this one.</p>"


def clean_html(html):
    count = 0

    def replace_p(m):
        nonlocal count
        attrs = m.group(1) or ''
        content = m.group(2)
        # Leave paragraphs that already have a class (spotlight-intro, answer, etc.)
        if 'class=' in attrs:
            return m.group(0)
        if DISCLAIMER_RE.search(content):
            count += 1
            return REPLACEMENT
        return m.group(0)

    updated = re.sub(r'<p(\s[^>]*)?>(.*?)</p>', replace_p, html, flags=re.DOTALL)
    return updated, count


class Command(BaseCommand):
    help = 'Replace unconfirmed-answer hedges in spotlight HTML with "Don\'t know this one."'

    def handle(self, *args, **options):
        grand_total = 0
        for lesson in Lesson.objects.order_by('module__number', 'number'):
            updated, count = clean_html(lesson.spotlight_html)
            if count:
                lesson.spotlight_html = updated
                lesson.save()
                self.stdout.write(
                    f'  Lesson {lesson.number} ({lesson.title}): replaced {count}'
                )
                grand_total += count

        if grand_total:
            self.stdout.write(self.style.SUCCESS(f'\nDone — {grand_total} replacement(s) total.'))
        else:
            self.stdout.write('No disclaimer phrases found.')
