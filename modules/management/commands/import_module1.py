import base64
import json
import re
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from modules.models import CourseModule, Lesson, Question

LESSON_TITLES = {
    1: 'What to Expect',
    2: 'Opportunities Abound',
    3: 'Personal Responsibilities & Expectations',
    4: 'Safety Never Takes a Break',
    5: 'What It Takes to Succeed',
}


class Command(BaseCommand):
    help = 'Import Module 1 (Constructing Your Future) from the original HTML file'

    def handle(self, *args, **options):
        html_path = Path(settings.BASE_DIR) / 'constructing_your_future_quiz.html'
        if not html_path.exists():
            self.stderr.write(f'HTML file not found at: {html_path}')
            return

        self.stdout.write(f'Reading {html_path.name} ...')
        html = html_path.read_text(encoding='utf-8')

        # --- Extract questions JS array ---
        m = re.search(r'const questions\s*=\s*\[(.*?)\];', html, re.DOTALL)
        if not m:
            self.stderr.write('Could not find questions array in HTML')
            return

        js_array = '[' + m.group(1) + ']'
        # Add quotes around unquoted JS object keys
        js_array = re.sub(r'([{,]\s*)(l|n|q|o|a|explain)\s*:', r'\1"\2":', js_array)

        try:
            raw_questions = json.loads(js_array)
        except json.JSONDecodeError as e:
            self.stderr.write(f'JSON parse error: {e}')
            return

        self.stdout.write(f'Parsed {len(raw_questions)} questions.')

        # --- Extract base64 image for Lesson 2, Q1 ---
        img_saved = False
        img_match = re.search(r'src="(data:image/png;base64,([^"]+))"', html)
        if img_match:
            img_data = img_match.group(2)
            img_dir = Path(settings.BASE_DIR) / 'modules' / 'static' / 'modules' / 'img'
            img_dir.mkdir(parents=True, exist_ok=True)
            img_path = img_dir / 'lesson2_q1.png'
            img_path.write_bytes(base64.b64decode(img_data))
            img_saved = True
            self.stdout.write(f'Saved image: {img_path.name}')

        # --- Extract spotlight HTML per lesson ---
        spotlight_html = {}
        for n in range(1, 6):
            pattern = (
                rf'<section[^>]+id="spotlight-lesson-{n}"[^>]*>(.*?)</section>'
            )
            sm = re.search(pattern, html, re.DOTALL)
            if sm:
                spotlight_html[n] = sm.group(1).strip()

        # --- Create / update Module 1 ---
        module, created = CourseModule.objects.update_or_create(
            number=1,
            defaults={
                'title': 'Constructing Your Future',
                'description': 'Lessons 1–5: introduction to the construction apprenticeship.',
            },
        )
        action = 'Created' if created else 'Updated'
        self.stdout.write(f'{action} Module 1: {module.title}')

        # --- Create / update Lessons ---
        lessons = {}
        for n, title in LESSON_TITLES.items():
            lesson, _ = Lesson.objects.update_or_create(
                module=module,
                number=n,
                defaults={
                    'title': title,
                    'spotlight_html': spotlight_html.get(n, ''),
                },
            )
            lessons[n] = lesson

        # --- Delete old questions and re-import ---
        deleted, _ = Question.objects.filter(lesson__module=module).delete()
        if deleted:
            self.stdout.write(f'Removed {deleted} old questions.')

        count = 0
        for q_data in raw_questions:
            lesson_num = q_data.get('l')
            lesson = lessons.get(lesson_num)
            if lesson is None:
                self.stderr.write(f"Unknown lesson number {lesson_num}, skipping.")
                continue

            has_image = (
                img_saved
                and lesson_num == 2
                and q_data.get('n') == 1
            )

            Question.objects.create(
                lesson=lesson,
                number=q_data['n'],
                text=q_data['q'],
                options=q_data['o'],
                correct_answer=q_data['a'],
                explanation=q_data.get('explain', ''),
                image_filename='lesson2_q1.png' if has_image else '',
            )
            count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Done! Imported {count} questions across 5 lessons for Module 1.'
            )
        )
