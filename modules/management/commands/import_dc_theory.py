from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from modules.models import CourseModule, Lesson, Question

from .import_intro_apprenticeship import build_spotlight, parse_questions

MODULE_NUMBER = 3
MODULE_TITLE = 'Electrical Theory 1: Direct Current'

# Questions the site can't show in their original form. Typed-number answers
# become multiple choice, with wrong options from the usual slip-ups (adding,
# dividing, wrong formula, misplaced decimal). "Select all that apply" becomes
# one combined choice, and dropdown matching becomes drag-and-drop matching.
EXTRA_QUESTIONS = [
    {
        'text': 'Determine how much power is consumed in a circuit when the current '
                'is 5 amps and the applied voltage is 44 volts.',
        'options': ['8.8 W', '49 W', '220 W', '2,200 W'],
        'correct': [2],
        'explain': "Watt's Law: P = I × E = 5 A × 44 V = 220 W.",
    },
    {
        'text': 'What would the total voltage in a circuit be if the current is 8 amps '
                'and the resistance is 30 ohms?',
        'options': ['3.75 V', '38 V', '240 V', '2,400 V'],
        'correct': [2],
        'explain': "Ohm's Law: E = I × R = 8 A × 30 Ω = 240 V.",
    },
    {
        'text': 'How much power is consumed in a circuit when the current is 12 amps '
                'and the voltage is 92 volts?',
        'options': ['7.67 W', '104 W', '1,104 W', '11,040 W'],
        'correct': [2],
        'explain': "Watt's Law: P = I × E = 12 A × 92 V = 1,104 W.",
    },
    # From screenshots (2026-12-05).
    {
        'text': 'OSHA and NFPA 70E must always be followed when using test instruments; '
                'in addition, ___ requirements, instructions, and procedures must also '
                'be followed. (Pick the choice that lists every correct answer.)',
        'options': [
            'application, facility, and manufacturer',
            'application, facility, manufacturer, and the NEC',
            'facility and manufacturer only',
            'manufacturer and the NEC only',
        ],
        'correct': [0],
        'explain': (
            'The NEC covers the installation (and removal) of conductors, cables, '
            'equipment, and raceways. It is not a safety compliance document covering '
            'how to perform tasks safely like the other documents listed.'
        ),
    },
    {
        'text': 'How much power is consumed in a circuit when the resistance is 22 ohms '
                'and the applied voltage is 58 volts? (Rounded to one decimal place.)',
        'options': ['2.6 W', '8.3 W', '152.9 W', '1,276 W'],
        'correct': [2],
        'explain': (
            "Step 1, Ohm's Law: I = E ÷ R = 58 V ÷ 22 Ω ≈ 2.636 A. "
            "Step 2, Watt's Law: P = I × E = 2.636 A × 58 V ≈ 152.9 W."
        ),
    },
    {
        'text': 'Determine the total resistance in a circuit where the power dissipated '
                'is 50 watts and the supplied voltage is 100 volts.',
        'options': ['0.5 Ω', '2 Ω', '200 Ω', '5,000 Ω'],
        'correct': [2],
        'explain': 'R = E² ÷ P = (100 V)² ÷ 50 W = 10,000 ÷ 50 = 200 Ω.',
    },
    {
        'text': 'Determine the total current in a circuit when the resistance is 30 ohms '
                'and the applied voltage is 60 volts.',
        'options': ['0.5 A', '2 A', '90 A', '1,800 A'],
        'correct': [1],
        'explain': "Ohm's Law: I = E ÷ R = 60 V ÷ 30 Ω = 2 A.",
    },
    {
        'text': 'What is the formula which defines the voltage drop across a load in an '
                'electrical circuit?',
        'options': ['Eₙ = Iₜ × Rₙ', 'Eₙ = Rₙ + Iₜ', 'Eₙ = Iₙ ÷ Rₙ', 'Eₙ = Rₙ ÷ Iₜ'],
        'correct': [0],
        'explain': '(ₙ = the load, ₜ = total.)',
    },
    {
        'text': "Which electrical formula should be used to find the maximum current that "
                "can be carried by a resistor if the resistor's resistance and wattage "
                "rating are known?",
        'options': ['I = R × P', 'I = P ÷ R', 'I = √(P ÷ R)', 'I = √(R ÷ P)'],
        'correct': [2],
        'explain': 'From P = I² × R, so I² = P ÷ R and I = √(P ÷ R).',
    },
    {
        'text': 'Determine how much power is consumed in a circuit when the resistance '
                'is 100 ohms and the applied voltage is 240 volts.',
        'options': ['2.4 W', '41.7 W', '576 W', '24,000 W'],
        'correct': [2],
        'explain': (
            "Step 1, Ohm's Law: I = E ÷ R = 240 V ÷ 100 Ω = 2.4 A. "
            "Step 2, Watt's Law: P = I × E = 2.4 A × 240 V = 576 W."
        ),
    },
    {
        'text': 'Match the following unit of measure definitions with the correct '
                'measurement term.',
        'options': ['Amp', 'Watt', 'Volt', 'Ohm'],
        'items': [
            {'text': 'The unit of measurement for electrical current', 'answer': 0},
            {'text': 'The unit of measurement for electrical power', 'answer': 1},
            {'text': 'The unit of measurement for electrical potential', 'answer': 2},
            {'text': 'The unit of measurement for the opposition to current flow', 'answer': 3},
        ],
    },
]

# Lesson 2. The series-circuit diagram is shared by several of the calculation
# questions; images live in modules/static/modules/img/ (cropped from the
# 2026-12-05 quiz screenshots).
SERIES_METERS = 'dc2_series_meters.png'
SERIES_4R = 'dc2_series_4r.png'
SYMBOLS_CIRCUIT = 'dc2_symbols_circuit.png'

LESSON2_QUESTIONS = [
    {
        'text': 'Which of the following are basic formulas used in a series circuit? '
                '(Pick the choice that lists every correct answer.)',
        'options': [
            'Eₜ = E₁ + E₂ + … Eₙ, Iₜ = I₁ = I₂ = … Iₙ, and Rₜ = R₁ + R₂ + … Rₙ',
            'Eₜ = E₁ + E₂ + … Eₙ, Iₜ = I₁ + I₂ + … Iₙ, and Rₜ = R₁ + R₂ + … Rₙ',
            'Iₜ = I₁ + I₂ + … Iₙ and Rₜ = R₁ + R₂ + … Rₙ only',
            'Eₜ = E₁ + E₂ + … Eₙ and Iₜ = I₁ + I₂ + … Iₙ only',
        ],
        'correct': [0],
        'explain': 'In series, voltages add, current is the same everywhere, and '
                   'resistances add. Currents only add in a parallel circuit.',
    },
    {
        'text': "Using Ohm's Law, what is the equation for total resistance when the "
                'total voltage and total current are known?',
        'options': ['Rₜ = Iₜ + Eₜ', 'Rₜ = Iₜ × Eₜ', 'Rₜ = Eₜ ÷ Iₜ', 'Rₜ = Iₜ ÷ Eₜ'],
        'correct': [2],
    },
    {
        'text': 'What equation represents the rule for total voltage in a series circuit?',
        'options': [
            'Eₜ = E₁ + E₂ + E₃ + … Eₙ',
            'Eₜ = E₁ − E₂ − E₃ − … Eₙ',
            'Eₜ = I ÷ R',
            'Eₜ = R ÷ I',
        ],
        'correct': [0],
    },
    {
        'text': 'When a circuit diagram shows components as symbols, it is called a(n) '
                '___ drawing.',
        'options': ['architectural', 'photographic', 'pictorial', 'schematic'],
        'correct': [3],
        'img': 'dc2_schematic_9v.png',
    },
    {
        'text': 'This ___ or ___ drawing shows components of a circuit as they would '
                'actually appear.',
        'options': [
            'architectural / component',
            'photographic / pictorial',
            'pictorial / architectural',
            'pictorial / component',
        ],
        'correct': [3],
        'img': 'dc2_pictorial.png',
    },
    {
        'text': 'What is the symbol for a resistor (or a load)?',
        'options': ['A', 'B', 'C', 'D', 'E'],
        'correct': [4],
        'explain': 'A = battery, B = switch, C = fuse, D = voltmeter, E = resistor.',
        'img': SYMBOLS_CIRCUIT,
    },
    {
        'text': 'What is the symbol for a fuse?',
        'options': ['A', 'B', 'C', 'D', 'E'],
        'correct': [2],
        'explain': 'A = battery, B = switch, C = fuse, D = voltmeter, E = resistor.',
        'img': SYMBOLS_CIRCUIT,
    },
    {
        'text': 'Match the symbols in the picture (top to bottom) to their correct term.',
        'options': ['Lamp', 'Resistor', 'Voltmeter', 'Battery', 'Fuse'],
        'items': [
            {'text': '1st symbol (top)', 'answer': 0},
            {'text': '2nd symbol', 'answer': 1},
            {'text': '3rd symbol', 'answer': 2},
            {'text': '4th symbol', 'answer': 3},
            {'text': '5th symbol (bottom)', 'answer': 4},
        ],
        'img': 'dc2_symbols_match.png',
    },
    {
        'text': 'Drag each term onto its schematic symbol (a–e in the picture). '
                'One term is not used.',
        'options': ['Battery', 'Switch', 'Fuse', 'Voltmeter', 'Resistor', 'Ammeter'],
        'items': [
            {'text': 'Symbol a', 'answer': 0},
            {'text': 'Symbol b', 'answer': 1},
            {'text': 'Symbol c', 'answer': 2},
            {'text': 'Symbol d', 'answer': 3},
            {'text': 'Symbol e', 'answer': 4},
        ],
        'img': 'dc2_symbols_drag.png',
    },
    # Calculations (typed answers in the real quiz).
    {
        'text': 'Determine the value of voltage measured across E₂, given: '
                'Eₜ = 90 V, E₁ = 14 V, E₃ = 31 V, and R₂ = 352 Ω.',
        'options': ['45 V', '59 V', '76 V', '135 V'],
        'correct': [0],
        'explain': 'Eₜ = E₁ + E₂ + E₃, so E₂ = Eₜ − E₁ − E₃ = 90 V − 14 V − 31 V = 45 V. '
                   '(R₂ is not needed.)',
        'img': SERIES_METERS,
    },
    {
        'text': 'Determine the value of voltage measured across E₂, given: '
                'Eₜ = 106 V, E₁ = 6 V, E₃ = 18 V, and R₂ = 395 Ω.',
        'options': ['24 V', '82 V', '88 V', '130 V'],
        'correct': [1],
        'explain': 'E₂ = Eₜ − E₁ − E₃ = 106 V − 6 V − 18 V = 82 V. (R₂ is not needed.)',
        'img': SERIES_METERS,
    },
    {
        'text': 'If the total resistance of the circuit is 111 ohms, determine the value '
                'of R₁, given: Rₜ = 111 Ω, R₂ = 22 Ω, R₃ = 12 Ω, and R₄ = 29 Ω.',
        'options': ['48 Ω', '63 Ω', '89 Ω', '174 Ω'],
        'correct': [0],
        'explain': 'Rₜ = R₁ + R₂ + R₃ + R₄, so R₁ = 111 Ω − 22 Ω − 12 Ω − 29 Ω = 48 Ω.',
        'img': SERIES_4R,
    },
    {
        'text': 'If the total resistance of the circuit is 211 ohms, determine the value '
                'of R₁, given: Rₜ = 211 Ω, R₂ = 40 Ω, R₃ = 7 Ω, and R₄ = 18 Ω.',
        'options': ['65 Ω', '146 Ω', '171 Ω', '276 Ω'],
        'correct': [1],
        'explain': 'R₁ = Rₜ − R₂ − R₃ − R₄ = 211 Ω − 40 Ω − 7 Ω − 18 Ω = 146 Ω.',
        'img': SERIES_4R,
    },
    {
        'text': 'Determine the total current, Iₜ, for the circuit, given: Eₜ = 184 V, '
                'E₁ = 26 V, E₃ = 26 V, and R₂ = 422 Ω. (Rounded to two decimal places.)',
        'options': ['0.06 A', '0.12 A', '0.31 A', '0.44 A'],
        'correct': [2],
        'explain': 'Step 1: E₂ = 184 V − 26 V − 26 V = 132 V. '
                   'Step 2: I₂ = E₂ ÷ R₂ = 132 V ÷ 422 Ω ≈ 0.3128 A. '
                   'Step 3: in series Iₜ = I₂ ≈ 0.31 A.',
        'img': SERIES_METERS,
    },
    {
        'text': 'Determine the total current, Iₜ, for the circuit, given: Eₜ = 233 V, '
                'E₁ = 31 V, E₃ = 21 V, and R₂ = 349 Ω. (Rounded to two decimal places.)',
        'options': ['0.09 A', '0.15 A', '0.52 A', '0.67 A'],
        'correct': [2],
        'explain': 'Step 1: E₂ = 233 V − 31 V − 21 V = 181 V. '
                   'Step 2: I₂ = E₂ ÷ R₂ = 181 V ÷ 349 Ω ≈ 0.5186 A. '
                   'Step 3: in series Iₜ = I₂ ≈ 0.52 A.',
        'img': SERIES_METERS,
    },
    {
        'text': 'Determine the value of the resistor, R₁, given: Eₜ = 233 V, E₁ = 33 V, '
                'E₃ = 24 V, and R₂ = 137 Ω. (Rounded to one decimal place.)',
        'options': ['5.3 Ω', '19.4 Ω', '25.7 Ω', '44.4 Ω'],
        'correct': [2],
        'explain': 'Step 1: E₂ = 233 V − 33 V − 24 V = 176 V. '
                   'Step 2: I₂ = 176 V ÷ 137 Ω ≈ 1.2847 A. '
                   'Step 3: Iₜ = I₁ = I₂. '
                   'Step 4: R₁ = E₁ ÷ I₁ = 33 V ÷ 1.2847 A ≈ 25.7 Ω.',
        'img': SERIES_METERS,
    },
    {
        'text': 'Determine the value of the resistor, R₁, given: Eₜ = 201 V, E₁ = 28 V, '
                'E₃ = 45 V, and R₂ = 170 Ω. (Rounded to one decimal place.)',
        'options': ['4.6 Ω', '23.7 Ω', '37.2 Ω', '97.0 Ω'],
        'correct': [2],
        'explain': 'Step 1: E₂ = 201 V − 28 V − 45 V = 128 V. '
                   'Step 2: I₂ = 128 V ÷ 170 Ω ≈ 0.7529 A. '
                   'Step 3: Iₜ = I₁ = I₂. '
                   'Step 4: R₁ = E₁ ÷ I₁ = 28 V ÷ 0.7529 A ≈ 37.2 Ω.',
        'img': SERIES_METERS,
    },
]

LESSONS = [
    {
        'number': 1,
        'title': 'Introduction to DC Theory: Terminology and the Basics',
        'source': 'DC Theory Lesson 1 quiz questions.txt',
        'extra_questions': EXTRA_QUESTIONS,
        # Hand-written study guide (HTML with inline SVG diagrams), relative to BASE_DIR.
        'spotlight_file': 'modules/spotlights/dc_theory_l1.html',
    },
    {
        'number': 2,
        'title': 'Series Circuits',
        'source': 'DC Theory Lesson 2 quiz questions.txt',
        'extra_questions': LESSON2_QUESTIONS,
        'spotlight_file': 'modules/spotlights/dc_theory_l2.html',
    },
]


class Command(BaseCommand):
    help = 'Import the Electrical Theory 1: Direct Current lessons from the quiz text files'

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
            path = Path(settings.BASE_DIR) / spec['source']
            if not path.exists():
                raise CommandError(f'Text file not found at: {path}')
            questions = parse_questions(path.read_text(encoding='utf-8').splitlines())
            questions += spec['extra_questions']

            if spec.get('spotlight_file'):
                spotlight_path = Path(settings.BASE_DIR) / spec['spotlight_file']
                spotlight_html = spotlight_path.read_text(encoding='utf-8')
            else:
                spotlight_html = build_spotlight(
                    spec['number'], spec['title'], questions, module_number=MODULE_NUMBER,
                )

            lesson, _ = Lesson.objects.update_or_create(
                module=module,
                number=spec['number'],
                defaults={'title': spec['title'], 'spotlight_html': spotlight_html},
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
                    explanation=q.get('explain', ''),
                    image_filename=q.get('img', ''),
                )
                for number, q in enumerate(questions, start=1)
            )
            self.stdout.write(f"Lesson {spec['number']}: imported {len(questions)} questions.")
            total += len(questions)

        self.stdout.write(self.style.SUCCESS(f'Done! Imported {total} questions into {module}.'))
