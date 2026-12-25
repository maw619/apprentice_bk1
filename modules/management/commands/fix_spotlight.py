"""
One-time fixup command for spotlight items that need manual correction.
Re-running this is safe — it replaces the target items each time.
"""
import re
from django.core.management.base import BaseCommand
from modules.models import Lesson


LESSON4_ITEM1 = (
    '<article class="spotlight-item">'
    '<h3>1. What should you do to protect yourself against injuries caused by yard equipment?</h3>'
    '<ul class="spotlight-choices">'
    '<li class="sc-wrong"><span class="sc-letter">a.</span>'
    '<span class="sc-text">Always turn off equipment before emptying or unclogging.</span>'
    '<span class="sc-verdict">Incorrect</span></li>'
    '<li class="sc-wrong"><span class="sc-letter">b.</span>'
    '<span class="sc-text">Let kids do it instead.</span>'
    '<span class="sc-verdict">Incorrect</span></li>'
    '<li class="sc-wrong"><span class="sc-letter">c.</span>'
    '<span class="sc-text">Seek out training in proper usage of equipment.</span>'
    '<span class="sc-verdict">Incorrect</span></li>'
    '<li class="sc-wrong"><span class="sc-letter">d.</span>'
    '<span class="sc-text">Wear protective gear.</span>'
    '<span class="sc-verdict">Incorrect</span></li>'
    '<li class="sc-correct"><span class="sc-letter">e.</span>'
    '<span class="sc-text">a. and d.</span>'
    '<span class="sc-verdict">Correct</span></li>'
    '<li class="sc-wrong"><span class="sc-letter">f.</span>'
    '<span class="sc-text">c. and d.</span>'
    '<span class="sc-verdict">Incorrect</span></li>'
    '</ul>'
    '</article>'
)


def replace_nth_article(html, n, replacement):
    """Replace the nth <article ...>...</article> (1-based) in html."""
    pattern = re.compile(r'<article\b[^>]*>.*?</article>', re.DOTALL)
    matches = list(pattern.finditer(html))
    if len(matches) < n:
        return None, html
    m = matches[n - 1]
    return m.group(0), html[:m.start()] + replacement + html[m.end():]


class Command(BaseCommand):
    help = 'Fix specific spotlight items with correct content'

    def handle(self, *args, **options):
        try:
            lesson4 = Lesson.objects.get(number=4)
        except Lesson.DoesNotExist:
            self.stdout.write(self.style.ERROR('Lesson 4 not found — run import_module1 first.'))
            return

        original, new_html = replace_nth_article(lesson4.spotlight_html, 1, LESSON4_ITEM1)
        if original is None:
            self.stdout.write(self.style.ERROR('Could not locate first spotlight item in Lesson 4.'))
            return

        lesson4.spotlight_html = new_html
        lesson4.save()
        self.stdout.write(self.style.SUCCESS('Lesson 4 spotlight item 1 updated.'))
