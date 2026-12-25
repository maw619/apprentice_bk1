"""2031 Period 1 syllabus, one entry per class day.

Transcribed from documents/2031_Period_1_Syllabus_with_Class_Dates.pdf.
Each item is (kind, subject, lesson number, title, questions), kind being
'test', 'lesson' or 'lab'.
"""
from datetime import date

CYF = 'Constructing Your Future'
CSF = 'Conduit System Fabrication 1'
ITA = 'Introduction to Apprenticeship'
EJI = 'Electrical Job Information 1'
DC = 'Electrical Theory 1 – DC'
CD = 'Construction Drawings'
AC = 'Applied Codeology'
CSP1 = 'Code, Standards, and Practices 1'
CSP2 = 'Code, Standards, and Practices 2'
CONDUIT = 'Conduit Fabrication'
APPS = 'Applications'

SYLLABUS = [
    {'session': 1, 'date': date(2026, 9, 18), 'total': 69, 'items': [
        ('lesson', CYF, 4, 'Safety Never Takes a Break', 20),
        ('lesson', CYF, 5, 'What It Takes to Succeed', 20),
        ('lesson', CSF, 1, 'Raceways and Conduit Systems', 10),
        ('lesson', CSF, 2, 'Cutting and Threading', 9),
        ('lesson', CSF, 3, 'Hand Bending 90 Degree Bends', 10),
        ('lab', 'Conduit', None, 'Introduction to the Conduit Lab: Expectations', None),
        ('lab', APPS, None, 'Introduction to the Switch Lab: Expectations', None),
    ]},
    {'session': 2, 'date': date(2026, 10, 9), 'total': 164, 'items': [
        ('lesson', ITA, 1, 'Welcome to the Beginning of Your Electrical Career', 30),
        ('lesson', ITA, 2, 'Preparing for Your Apprenticeship', 36),
        ('lesson', ITA, 3, 'Economics of Working in Construction', 37),
        ('lesson', ITA, 4, 'Organized Electrical Industry', 37),
        ('lesson', ITA, 5, 'Reaping the Rewards of the IBEW–NECA Partnership', 24),
        ('lab', CSF, None, 'Gain, Take Up & 90 Degree Bends (Arrow Method)', None),
        ('lab', APPS, None, 'Ladder Safety', None),
        ('lab', APPS, None, 'Switch Lab: Tool Use & Device Terminations', None),
    ]},
    {'session': 3, 'date': date(2026, 10, 30), 'total': 78, 'items': [
        ('test', CYF, None, 'Block Test', None),
        ('lesson', EJI, 1, 'Safety and Awareness in the Workplace of an Electrical Worker', 20),
        ('lesson', EJI, 2, 'Identify Some Basic Tools and Common Materials of the Electrical Trade', 20),
        ('lesson', CSF, 4, 'Hand Bending Offsets and Kicks', 18),
        ('lesson', CSF, 5, 'Hand Bending Saddles and Corner Offsets', 11),
        ('lesson', CSF, 6, 'Underground Conduit Installation', 9),
        ('lab', APPS, None, 'Switch Lab: Basic Circuit SP Switch', None),
        ('lab', CONDUIT, None, '90 Degree Back to Back (Star Method)', None),
        ('lab', ITA, None, 'What You Should Have Learned', None),
    ]},
    {'session': 4, 'date': date(2026, 11, 20), 'total': 99, 'items': [
        ('test', ITA, None, 'Block Test', None),
        ('lesson', DC, 1, 'Introduction to DC Theory: Terminology and the Basics', 28),
        ('lesson', DC, 2, 'Series Circuit', 28),
        ('lesson', CD, 1, 'Introduction to Blueprints and the Design Process', 8),
        ('lesson', EJI, 3, 'Basics of Insulated Conductors', 20),
        ('lesson', EJI, 4, 'Choosing and Installing Anchors and Fasteners', 15),
        ('lab', CSF, None, 'Trigonometry Functions', None),
        ('lab', CSF, None, '90 Degree with Kick & Offsets', None),
        ('lab', APPS, None, 'Switch Lab: Basic Circuit Receptacle', None),
    ]},
    {'session': 5, 'date': date(2026, 12, 11), 'total': 104, 'items': [
        ('lesson', CD, 2, 'Scaling and Dimensions', 21),
        ('lesson', CD, 3, 'Plan Views', 14),
        ('lesson', EJI, 5, 'Types of Building Construction', 29),
        ('lesson', EJI, 6, 'Conductor Insulation', 20),
        ('lesson', EJI, 7, 'Devices and Switches', 20),
        ('lab', CONDUIT, None, '90 Degree with Kick & Offsets (continued)', None),
        ('lab', DC, None, 'Series Circuit Paper Lab', None),
        ('lab', AC, None, 'Pre-Course Assessment', None),
        ('lab', APPS, None, 'Switch Lab: Basic Circuit Switched Receptacle', None),
        ('lab', CD, None, 'In-Class Activity 1', None),
    ]},
    {'session': 6, 'date': date(2027, 1, 22), 'total': 99, 'items': [
        ('test', 'Conduit System Fabrication', None, 'Block Test', None),
        ('lesson', EJI, 8, 'Introduction to Firestopping', 20),
        ('lesson', EJI, 9, 'Sizing the Building Wire', 10),
        ('lesson', AC, None, 'Pre-Course Assessment', None),
        ('lesson', AC, 1, 'Overview, Organization and Chapter 1 of the NEC', 14),
        ('lesson', CD, 4, 'Elevations', 11),
        ('lesson', CD, 5, 'Details and Sections', 13),
        ('lesson', DC, 3, 'Parallel Circuits', 31),
        ('lab', DC, None, 'Series Circuit Electronic Trainer', None),
        ('lab', CONDUIT, None, '3 & 4 Point Saddles', None),
    ]},
    {'session': 7, 'date': date(2027, 2, 12), 'total': 56, 'items': [
        ('lesson', AC, 2, 'Planning the Installation', 13),
        ('lesson', AC, 3, 'Building the Installation', 16),
        ('lesson', AC, 4, 'Using the Electricity', 15),
        ('lesson', CSP1, 1, 'Introduction to the NEC', 12),
        ('lab', CD, None, 'In-Class Activity 2', None),
        ('lab', EJI, None, 'Everything You Should Have Learned', None),
        ('lab', DC, None, 'Parallel Circuits Paper Lab', None),
        ('lab', CONDUIT, None, "Continued Practice: 90's, Saddles and Offsets", None),
        ('lab', APPS, None, 'Switch Lab', None),
    ]},
    {'session': 8, 'date': date(2027, 3, 5), 'total': 44, 'items': [
        ('test', EJI, None, 'Block Test', None),
        ('lesson', AC, 4, 'Special Occupancies', 12),
        ('lesson', CSP1, 2, 'Interpreting Language of the NEC', 10),
        ('lesson', CD, 6, 'Schedules and Specifications', 22),
        ('lab', DC, None, 'Parallel Circuits Electronic Trainer', None),
        ('lab', AC, None, 'In-Class Participation', None),
    ]},
    {'session': 9, 'date': date(2027, 3, 26), 'total': 52, 'items': [
        ('lesson', AC, 6, 'Special Equipment of the NEC', 15),
        ('lesson', AC, 7, 'Special Conditions', 9),
        ('lesson', AC, 8, 'Communications', 8),
        ('lesson', CSP1, 3, 'Understanding and Applying Article 110', 20),
        ('lab', DC, None, 'Series Circuit Electronic Trainer', None),
        ('lab', CD, None, 'In-Class Activity 3', None),
        ('lab', 'Switch Application Evaluation', None, 'Switch Lab', None),
    ]},
    {'session': 10, 'date': date(2027, 4, 16), 'total': 23, 'items': [
        ('test', CD, None, 'Block Test', None),
        ('lesson', AC, 9, 'Tables and the Informative Annex', 9),
        ('lesson', AC, 10, 'The Codeology Method', 14),
        ('lab', APPS, None, 'Switch Lab', None),
    ]},
    {'session': 11, 'date': date(2027, 5, 7), 'total': 47, 'items': [
        ('test', CSP1, None, 'Block Test', None),
        ('lesson', CSP2, 1, 'An Introduction to Branch Circuits', 12),
        ('lesson', CSP2, 2, 'Feeders and Outside Branch Circuits', 10),
        ('lab', AC, None, 'In-Class Participation', 25),
        ('lab', DC, None, 'Parallel Circuits Electronic Trainer', None),
        ('lab', APPS, None, 'Hands-On Applications: Switching and Plugging', None),
    ]},
    {'session': 12, 'date': date(2027, 5, 28), 'total': 46, 'items': [
        ('lesson', DC, 4, 'Combination Circuits', 25),
        ('lesson', DC, 5, 'DC Circuit Analysis', 21),
        ('lab', DC, None, 'Combination Circuits Paper Lab', None),
        ('lab', CONDUIT, None, 'Continued Practice: 90s, Offsets, and Saddles', None),
        ('lab', APPS, None, 'Wire Pull', None),
    ]},
    {'session': 13, 'date': date(2027, 6, 18), 'total': 44, 'items': [
        ('test', AC, None, 'Block Test', None),
        ('lesson', CSP2, 3, 'Services', 10),
        ('lesson', CSP2, 4, 'Conduit Raceway Basics', 14),
        ('lesson', DC, 6, 'Switches and Conductors', 20),
        ('lab', DC, None, 'Combination Circuit Paper Lab', None),
        ('lab', DC, None, 'Combination Circuit Electronic Trainer', None),
    ]},
    {'session': 14, 'date': date(2027, 7, 9), 'tentative': True, 'total': 38, 'items': [
        ('test', CONDUIT, None, 'Hands-On Test', None),
        ('lesson', DC, 7, 'Magnetism and Electromagnetism', 22),
        ('lesson', DC, 10, 'Final Circuit Assessments', 'All'),
        ('lesson', CSP2, 5, 'NEC Requirements for Cable Assemblies', 16),
        ('lab', APPS, None, 'Panel Terminations', None),
    ]},
    {'session': 15, 'date': date(2027, 8, 20), 'total': 30, 'items': [
        ('test', DC, None, 'Block Test', None),
        ('lesson', CSP2, 6, 'General Requirements for Wiring Methods and Materials', 12),
        ('lesson', CSP2, 7, 'Conductors for General Wiring', 18),
        ('lab', APPS, None, 'Knock Out', None),
    ]},
    {'session': 16, 'date': date(2027, 9, 10), 'total': 0, 'items': [
        ('test', CSP2, None, 'Block Test', None),
        ('lab', APPS, None, 'Applications', None),
    ]},
]

SYLLABUS_BY_DATE = {s['date']: s for s in SYLLABUS}
