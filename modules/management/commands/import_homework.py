"""Load the Period 1 homework schedule for the Homework tab.

Run:  py manage.py import_homework
Re-running replaces the whole schedule, so edit SCHEDULE below and run again.
"""
from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from modules.models import HomeworkLesson, HomeworkSession

DC = 'Electrical Theory 1 – DC'
CD = 'Construction Drawings'
EJI = 'Electrical Job Information 1'
AC = 'Applied Codeology'
CSP1 = 'Code, Standards, and Practices 1'
CSP2 = 'Code, Standards, and Practices 2'

# (number, start, due, {flags}, [(course, lesson#, title), ...])
SCHEDULE = [
    (4, date(2026, 11, 20), date(2026, 12, 11), {}, [
        (DC, 1, 'Introduction to DC Theory: Terminology and the Basics'),
        (DC, 2, 'Series Circuit'),
        (CD, 1, 'Introduction to Blueprints and the Design Process'),
        (EJI, 3, 'Basics of Insulated Conductors'),
        (EJI, 4, 'Choosing and Installing Anchors and Fasteners'),
    ]),
    (5, date(2026, 12, 11), date(2027, 1, 22), {}, [
        (CD, 2, 'Scaling and Dimensions'),
        (CD, 3, 'Plan Views'),
        (EJI, 5, 'Types of Building Construction'),
        (EJI, 6, 'Conductor Insulation'),
        (EJI, 7, 'Devices and Switches'),
    ]),
    (6, date(2027, 1, 22), date(2027, 2, 12), {}, [
        (EJI, 8, 'Introduction to Firestopping'),
        (EJI, 9, 'Sizing the Building Wire'),
        (AC, 1, 'Overview, Organization and Chapter 1 of the NEC'),
        (CD, 4, 'Elevations'),
        (CD, 5, 'Details and Sections'),
        (DC, 3, 'Parallel Circuits'),
    ]),
    (7, date(2027, 2, 12), date(2027, 3, 5), {}, [
        (AC, 2, 'Planning the Installation'),
        (AC, 3, 'Building the Installation'),
        (AC, 4, 'Using the Electricity'),
        (CSP1, 1, 'Introduction to the NEC'),
    ]),
    (8, date(2027, 3, 5), date(2027, 3, 26), {}, [
        (AC, 4, 'Special Occupancies'),
        (CSP1, 2, 'Interpreting Language of the NEC'),
        (CD, 6, 'Schedules and Specifications'),
    ]),
    (9, date(2027, 3, 26), date(2027, 4, 16), {}, [
        (AC, 6, 'Special Equipment of the NEC'),
        (AC, 7, 'Special Conditions'),
        (AC, 8, 'Communications'),
        (CSP1, 3, 'Understanding and Applying Article 110'),
    ]),
    (10, date(2027, 4, 16), date(2027, 5, 7), {}, [
        (AC, 9, 'Tables and the Informative Annex'),
        (AC, 10, 'The Codeology Method'),
    ]),
    (11, date(2027, 5, 7), date(2027, 5, 28), {}, [
        (CSP2, 1, 'An Introduction to Branch Circuits'),
        (CSP2, 2, 'Feeders and Outside Branch Circuits'),
    ]),
    (12, date(2027, 5, 28), date(2027, 6, 18), {}, [
        (DC, 4, 'Combination Circuits'),
        (DC, 5, 'DC Circuit Analysis'),
    ]),
    (13, date(2027, 6, 18), date(2027, 7, 9), {'due_tentative': True}, [
        (CSP2, 3, 'Services'),
        (CSP2, 4, 'Conduit Raceway Basics'),
        (DC, 6, 'Switches and Conductors'),
    ]),
    (14, date(2027, 7, 9), date(2027, 8, 20), {'start_tentative': True}, [
        (DC, 7, 'Magnetism and Electromagnetism'),
        (DC, 10, 'Final Circuit Assessments'),
        (CSP2, 5, 'NEC Requirements for Cable Assemblies'),
    ]),
    (15, date(2027, 8, 20), date(2027, 9, 10), {}, [
        (CSP2, 6, 'General Requirements for Wiring Methods and Materials'),
        (CSP2, 7, 'Conductors for General Wiring'),
    ]),
    (16, date(2027, 9, 10), None, {
        'note': 'No online lesson homework. Code, Standards, and Practices 2 block test and applications lab.',
    }, []),
]


class Command(BaseCommand):
    help = 'Load the Period 1 homework schedule (replaces any existing schedule).'

    @transaction.atomic
    def handle(self, *args, **options):
        HomeworkSession.objects.all().delete()
        lesson_count = 0
        for number, start, due, flags, lessons in SCHEDULE:
            session = HomeworkSession.objects.create(
                number=number, start_date=start, due_date=due,
                start_tentative=flags.get('start_tentative', False),
                due_tentative=flags.get('due_tentative', False),
                note=flags.get('note', ''),
            )
            for i, (course, num, title) in enumerate(lessons, start=1):
                HomeworkLesson.objects.create(
                    session=session, order=i, course=course, lesson_number=num, title=title,
                )
                lesson_count += 1
        self.stdout.write(self.style.SUCCESS(
            f'Loaded {len(SCHEDULE)} sessions, {lesson_count} lessons.'
        ))
