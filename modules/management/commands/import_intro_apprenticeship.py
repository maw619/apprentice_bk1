import re
from html import escape
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.templatetags.static import static

from modules.models import CourseModule, Lesson, Question
from modules.spotlight_data import SPOTLIGHTS

MODULE_NUMBER = 2
MODULE_TITLE = 'Introduction to Apprenticeship'

REPRESENTED, NOT_REPRESENTED = 0, 1

# Drag-and-drop questions aren't in the text export; these come from screenshots.
DRAG_QUESTIONS = [
    {
        'text': (
            'IBEW members work in a variety of fields. Drag and drop to indicate '
            'which industries are and are not represented by the IBEW.'
        ),
        'options': ['Represented', 'Not represented'],
        'items': [
            {'text': 'Construction', 'answer': REPRESENTED},
            {'text': 'Government', 'answer': REPRESENTED},
            {'text': 'Railroads', 'answer': REPRESENTED},
            {'text': 'Education', 'answer': NOT_REPRESENTED},
            {'text': 'Broadcasting', 'answer': REPRESENTED},
            {'text': 'Airline', 'answer': NOT_REPRESENTED},
            {'text': 'Utilities', 'answer': REPRESENTED},
        ],
    },
]

ASSET, LIABILITY = 0, 1

# Lesson 3 drag-and-drop / dropdown questions, from screenshots.
LESSON3_DRAG_QUESTIONS = [
    {
        'text': 'Drag and drop to indicate whether each item is an asset or a liability.',
        'options': ['Asset', 'Liability'],
        'items': [
            {'text': 'Vehicle you personally own', 'answer': ASSET},
            {'text': 'Balance of mortgage still owed', 'answer': LIABILITY},
            {'text': 'Credit card balance', 'answer': LIABILITY},
            {'text': 'Utility bills', 'answer': LIABILITY},
            {'text': 'Amount of mortgage paid off to date', 'answer': ASSET},
            {'text': 'Checking or savings account', 'answer': ASSET},
        ],
    },
    {
        'text': (
            'Indicate the order in which the following steps to improving your '
            'finances should be implemented.'
        ),
        'options': [
            'Determine your current financial standing',
            'Decide on financial goals',
            'Develop a financial plan and budget',
            'Put the plan into action',
        ],
        'items': [
            {'text': 'Step 1', 'answer': 1},
            {'text': 'Step 2', 'answer': 0},
            {'text': 'Step 3', 'answer': 2},
            {'text': 'Step 4', 'answer': 3},
        ],
    },
    {
        'text': 'Match the shifts to their common name.',
        'options': ['Day shift', 'Swing shift', 'Graveyard shift'],
        'items': [
            {'text': '1st Shift', 'answer': 0},
            {'text': '2nd Shift', 'answer': 1},
            {'text': '3rd Shift', 'answer': 2},
        ],
    },
]

LESSONS = [
    {
        'number': 1,
        'title': 'Welcome to the Beginning of Your Electrical Career!',
        'source': (
            'Introduction to Apprenticeship Lesson 1- '
            'Welcome to the Beginning of Your Electrical Career!.txt'
        ),
        'drag_questions': DRAG_QUESTIONS,
    },
    {
        'number': 2,
        'title': 'Preparing for Your Apprenticeship',
        'source': 'Lesson 2 - Preparing for Your Apprenticeship quiz questions.txt',
        'drag_questions': [],
    },
    {
        'number': 3,
        'title': 'The Economics of Working in Construction',
        'source': 'Lesson 3 quiz questions.txt',
        'drag_questions': LESSON3_DRAG_QUESTIONS,
    },
    {
        'number': 4,
        'title': 'The Organized Electrical Industry',
        'source': 'Lesson 4 quiz questions.txt',
        'drag_questions': [],
    },
    {
        'number': 5,
        'title': 'Reaping the Rewards of the IBEW–NECA Partnership',
        'source': 'Lesson 5 quiz questions.txt',
        'drag_questions': [],
        # question-text fragment -> image in modules/static/modules/img/
        'images': {'greatest concentration of JATC': 'us_map_regions.png'},
    },
]

LETTER_RE = re.compile(r'^([a-f])\.$')
# True/False questions put the option and verdict on one line: "True Incorrect".
TRUE_FALSE_RE = re.compile(r'^(True|False) (Correct|Incorrect)$')
VERDICTS = {'Correct', 'Incorrect'}
SKIP_LINES = {'Feedback', 'Select one:'}


def clean_text(text):
    """Turn the source's '   ?   ' blanks into ___ and drop a stray trailing colon."""
    text = re.sub(r'\s+\?\s+', ' ___ ', f' {text.strip()} ').strip()
    return text.replace(' ___ .', ' ___.').replace(' ___ ,', ' ___,').rstrip(' :')


def parse_questions(lines):
    """Parse the exported quiz text into question dicts, skipping exact repeats."""
    questions = []
    current = None
    pending = iter(line.strip() for line in lines if line.strip())

    for line in pending:
        if line in SKIP_LINES:
            continue
        if LETTER_RE.match(line):
            if current is None:
                raise CommandError(f'Option found before any question: {line}')
            current['options'].append(clean_text(next(pending)))
        elif m := TRUE_FALSE_RE.match(line):
            current['options'].append(m.group(1))
            if m.group(2) == 'Correct':
                current['correct'].append(len(current['options']) - 1)
        elif line in VERDICTS:
            if line == 'Correct':
                current['correct'].append(len(current['options']) - 1)
        else:
            current = {'text': clean_text(line), 'options': [], 'correct': []}
            questions.append(current)

    seen = set()
    unique = []
    for q in questions:
        key = (q['text'], tuple(q['options']))
        if key not in seen:
            seen.add(key)
            unique.append(q)

    for q in unique:
        if len(q['correct']) != 1 or len(q['options']) < 2:
            raise CommandError(f"Bad answer data for question: {q['text']}")
    return unique


def build_written_spotlight(spotlight):
    """Render a hand-written Q&A spotlight in the same style as Module 1."""
    parts = [
        f'<h2>{escape(spotlight["heading"])}</h2>',
        f'<p class="spotlight-intro">{escape(spotlight["intro"])}</p>',
    ]
    for number, (question, answer, confirmed, *extra) in enumerate(spotlight['items'], start=1):
        if confirmed:
            body = f'<p class="answer"><strong>Answer:</strong> {escape(answer)}</p>'
        else:
            body = f'<p>{escape(answer)}</p>'
        if extra:
            image, caption = extra[0]
            body += (
                '<figure class="spotlight-figure">'
                f'<img src="{static("modules/img/" + image)}" alt="{escape(caption)}" loading="lazy">'
                f'<figcaption>{escape(caption)}</figcaption></figure>'
            )
        parts.append(
            f'<article class="spotlight-item"><h3>{number}. {escape(question)}</h3>{body}</article>'
        )
    return ''.join(parts)


def build_spotlight(lesson_number, lesson_title, questions, module_number=MODULE_NUMBER):
    spotlight = SPOTLIGHTS.get((module_number, lesson_number))
    if spotlight:
        return build_written_spotlight(spotlight)
    parts = [
        f'<h2>Lesson {lesson_number} — {escape(lesson_title)}</h2>',
        '<p class="spotlight-intro">Study guide with the answer marked for '
        'each practice quiz question.</p>',
    ]
    for number, q in enumerate(questions, start=1):
        choices = []
        if 'items' in q:
            for i, item in enumerate(q['items']):
                choices.append(
                    '<li class="sc-correct">'
                    f'<span class="sc-letter">{chr(97 + i)}.</span>'
                    f'<span class="sc-text">{escape(item["text"])}</span>'
                    f'<span class="sc-verdict">{escape(q["options"][item["answer"]])}</span>'
                    '</li>'
                )
        else:
            for i, option in enumerate(q['options']):
                is_correct = i == q['correct'][0]
                choices.append(
                    f'<li class="{"sc-correct" if is_correct else "sc-wrong"}">'
                    f'<span class="sc-letter">{chr(97 + i)}.</span>'
                    f'<span class="sc-text">{escape(option)}</span>'
                    f'<span class="sc-verdict">{"Correct" if is_correct else "Incorrect"}</span>'
                    '</li>'
                )
        parts.append(
            f'<article class="spotlight-item"><h3>{number}. {escape(q["text"])}</h3>'
            f'<ul class="spotlight-choices">{"".join(choices)}</ul></article>'
        )
    return ''.join(parts)


class Command(BaseCommand):
    help = 'Import the Introduction to Apprenticeship lessons from the exported quiz text files'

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

        total = 0
        for spec in LESSONS:
            questions = []
            if spec['source']:
                path = Path(settings.BASE_DIR) / spec['source']
                if not path.exists():
                    raise CommandError(f'Text file not found at: {path}')
                questions = parse_questions(path.read_text(encoding='utf-8').splitlines())
            questions += spec['drag_questions']

            lesson, _ = Lesson.objects.update_or_create(
                module=module,
                number=spec['number'],
                defaults={
                    'title': spec['title'],
                    'spotlight_html': build_spotlight(spec['number'], spec['title'], questions),
                },
            )

            Question.objects.filter(lesson=lesson).delete()
            Question.objects.bulk_create(
                Question(
                    lesson=lesson,
                    number=number,
                    text=q['text'],
                    options=q['options'],
                    correct_answer=q['correct'][0] if 'correct' in q else 0,
                    drag_items=q.get('items', []),
                    image_filename=next(
                        (img for frag, img in spec.get('images', {}).items() if frag in q['text']),
                        '',
                    ),
                )
                for number, q in enumerate(questions, start=1)
            )
            self.stdout.write(f"Lesson {spec['number']}: imported {len(questions)} questions.")
            total += len(questions)

        self.stdout.write(
            self.style.SUCCESS(f'Done! Imported {total} questions into {module}.')
        )
