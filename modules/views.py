import json
import re
from datetime import date, timedelta
from types import SimpleNamespace

from django.conf import settings
from django.http import FileResponse, Http404, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.clickjacking import xframe_options_sameorigin
from django.views.decorators.http import require_http_methods

from .models import CourseModule, HomeworkSession, Lesson, SpotlightNote
from .syllabus_data import SYLLABUS_BY_DATE


# ── Class documents ──────────────────────────────────────────

DOCUMENT_EXTENSIONS = {'.pdf'}


def _list_documents():
    folder = settings.DOCUMENTS_DIR
    if not folder.is_dir():
        return []
    docs = []
    for f in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        if f.is_file() and f.suffix.lower() in DOCUMENT_EXTENSIONS:
            title = re.sub(r'\s*\(\d+\)$', '', f.stem)  # drop "(1)" copy suffixes
            docs.append({
                'filename': f.name,
                'title': title.replace('_', ' ').strip(),
                'size_kb': max(1, round(f.stat().st_size / 1024)),
            })
    return docs


def documents(request):
    docs = _list_documents()
    selected = request.GET.get('doc')
    current = next((d for d in docs if d['filename'] == selected), docs[0] if docs else None)
    return render(request, 'modules/documents.html', {
        'documents': docs,
        'current': current,
    })


@xframe_options_sameorigin
def document_file(request, filename):
    # Only serve files actually listed in the documents folder (blocks path tricks).
    if filename not in {d['filename'] for d in _list_documents()}:
        raise Http404('Document not found')
    download = request.GET.get('download') == '1'
    return FileResponse(open(settings.DOCUMENTS_DIR / filename, 'rb'),
                        as_attachment=download, filename=filename,
                        content_type='application/pdf')


def home(request):
    modules = CourseModule.objects.all()
    return render(request, 'modules/home.html', {'modules': modules})


def quiz(request, module_number):
    module = get_object_or_404(CourseModule, number=module_number)
    lessons = list(module.lessons.prefetch_related('questions').order_by('number'))

    questions_data = []
    for lesson in lessons:
        for q in lesson.questions.order_by('number'):
            entry = {
                'l': lesson.number,
                'n': q.number,
                'q': q.text,
                'o': q.options,
                'a': q.correct_answer,
            }
            if q.explanation:
                entry['explain'] = q.explanation
            if q.image_filename:
                entry['img'] = q.image_filename
            if q.drag_items:
                entry['items'] = q.drag_items
            questions_data.append(entry)

    lesson_names = {
        str(l.number): f"Lesson {l.number} — {l.title}"
        for l in lessons
    }

    return render(request, 'modules/quiz.html', {
        'module': module,
        'lessons': lessons,
        'questions_json': json.dumps(questions_data, ensure_ascii=False),
        'lesson_names_json': json.dumps(lesson_names, ensure_ascii=False),
    })


# ── Notes API ────────────────────────────────────────────────

def _note_to_dict(note):
    return {
        'id': note.id,
        'item_number': note.item_number,
        'author': note.author,
        'content': note.content,
        'image_data': note.image_data,
        'video_url': note.video_url,
    }


@require_http_methods(['GET', 'POST'])
def notes_api(request, module_number):
    module = get_object_or_404(CourseModule, number=module_number)

    if request.method == 'GET':
        lesson_id = request.GET.get('lesson_id')
        if not lesson_id:
            return JsonResponse({'error': 'lesson_id required'}, status=400)
        lesson = get_object_or_404(Lesson, id=lesson_id, module=module)
        notes = [_note_to_dict(n) for n in lesson.spotlight_notes.all()]
        return JsonResponse({'notes': notes})

    data = json.loads(request.body)
    lesson_id = data.get('lesson_id')
    item_number = data.get('item_number')
    content = (data.get('content') or '').strip()
    author = (data.get('author') or '').strip()
    image_data = (data.get('image_data') or '')
    video_url = (data.get('video_url') or '').strip()

    if not lesson_id or not item_number or not content:
        return JsonResponse({'error': 'lesson_id, item_number, and content are required'}, status=400)

    lesson = get_object_or_404(Lesson, id=lesson_id, module=module)
    note = SpotlightNote.objects.create(
        lesson=lesson,
        item_number=item_number,
        author=author,
        content=content,
        image_data=image_data,
        video_url=video_url,
    )
    return JsonResponse(_note_to_dict(note), status=201)


@require_http_methods(['PATCH', 'DELETE'])
def note_detail_api(request, module_number, note_id):
    module = get_object_or_404(CourseModule, number=module_number)
    note = get_object_or_404(SpotlightNote, id=note_id, lesson__module=module)

    if request.method == 'DELETE':
        note.delete()
        return JsonResponse({'ok': True})

    data = json.loads(request.body)
    if 'content' in data:
        note.content = (data['content'] or '').strip()
    if 'author' in data:
        note.author = (data['author'] or '').strip()
    if 'image_data' in data:
        note.image_data = data['image_data'] or ''
    if 'video_url' in data:
        note.video_url = (data['video_url'] or '').strip()
    note.save()
    return JsonResponse(_note_to_dict(note))


# ── Homework schedule ────────────────────────────────────────

# Course name → CSS colour key (styled like wire colours on the panel).
COURSE_COLORS = {
    'Electrical Theory 1 – DC': 'red',
    'Construction Drawings': 'blue',
    'Electrical Job Information 1': 'orange',
    'Applied Codeology': 'green',
    'Code, Standards, and Practices 1': 'purple',
    'Code, Standards, and Practices 2': 'brown',
}


# Block tests: (name, date, done). Set done to True once you've taken the test.
# Each test shows inside the session whose homework is due at that day's class.
BLOCK_TESTS = [
    ('Constructing Your Future', date(2026, 10, 30), True),
    ('Introduction to Apprenticeship', date(2026, 11, 20), True),
    ('Conduit System Fabrication 1', date(2027, 1, 22), False),
    ('Electrical Job Information 1', date(2027, 3, 5), False),
    ('Construction Drawings', date(2027, 4, 16), False),
    ('Code, Standards, and Practices 1', date(2027, 5, 7), False),
    ('Applied Codeology', date(2027, 6, 18), False),
    ('Electrical Theory 1: Direct Current', date(2027, 8, 20), False),
    ('Code, Standards, and Practices 2', date(2027, 9, 10), False),
]


def attach_block_tests(sessions, today):
    """Give each session a .tests list of the block tests that fall on it."""
    for s in sessions:
        s.tests = []
    for number, (name, day, done) in enumerate(BLOCK_TESTS, start=1):
        session = (next((s for s in sessions if s.due_date == day), None)
                   or next((s for s in sessions if not s.due_date and s.start_date == day), None))
        if session:
            session.tests.append({'number': number, 'name': name, 'date': day,
                                  'done': done, 'days_left': (day - today).days})


SYLLABUS_COLORS = {**COURSE_COLORS, 'Conduit System Fabrication 1': 'gray',
                   'Introduction to Apprenticeship': 'gray', 'Constructing Your Future': 'gray'}


def class_syllabus(day):
    """The syllabus for the class held on `day`, laid out like the printed PDF:
    rows in order, with repeated subjects and the LAB label merged via rowspan."""
    entry = SYLLABUS_BY_DATE.get(day)
    if not entry:
        return None
    rows = [{'kind': kind, 'subject': subject, 'number': number, 'title': title,
             'questions': questions}
            for kind, subject, number, title, questions in entry['items']]
    for i, r in enumerate(rows):
        prev = rows[i - 1] if i else None
        # Merge a subject cell into the one above when it repeats within the same kind.
        if prev and prev['subject'] == r['subject'] and prev['kind'] == r['kind'] != 'test':
            r['subject_span'] = 0
            owner = next(x for x in reversed(rows[:i]) if x['subject_span'])
            owner['subject_span'] += 1
        else:
            r['subject_span'] = 1
        if r['kind'] == 'lab':
            r['lab_span'] = 0 if prev and prev['kind'] == 'lab' else sum(
                1 for x in rows[i:] if x['kind'] == 'lab')
    return {'session': entry['session'], 'date': entry['date'],
            'tentative': entry.get('tentative', False), 'total': entry['total'],
            'rows': rows}


def syllabus_only_sessions(known_sessions):
    """Past homework the DB doesn't hold, rebuilt from the syllabus: the lessons
    listed for a class are the homework due at that class."""
    known_dues = {s.due_date for s in known_sessions}
    first = min((s.start_date for s in known_sessions), default=None)
    classes = sorted(SYLLABUS_BY_DATE.values(), key=lambda e: e['date'])
    out = []
    for i, entry in enumerate(classes):
        day = entry['date']
        if day in known_dues or (first and day > first):
            continue
        number = entry['session'] - 1
        lessons = [SimpleNamespace(course=subject, lesson_number=num, title=title)
                   for kind, subject, num, title, _ in entry['items'] if kind == 'lesson']
        out.append(SimpleNamespace(
            number=number, label=None if number else 'Pre',
            start_date=classes[i - 1]['date'] if i else day, due_date=day,
            ends_on=day - timedelta(days=1), start_tentative=False,
            due_tentative=entry.get('tentative', False), note='', lessons=lessons))
    return out


def homework(request):
    today = timezone.localdate()
    # ?today=YYYY-MM-DD previews the panel as of another date.
    try:
        today = date.fromisoformat(request.GET['today'])
    except (KeyError, ValueError):
        pass

    db_sessions = list(HomeworkSession.objects.prefetch_related('lessons'))
    all_sessions = syllabus_only_sessions(db_sessions) + db_sessions
    sessions = [s for s in all_sessions if s.ends_on >= today]
    # Finished sessions stay viewable, oldest first (shown above the current one).
    past = [s for s in all_sessions if s.ends_on < today]

    for s in all_sessions:
        s.is_live = s.start_date <= today
        s.lesson_list = s.lessons if isinstance(s.lessons, list) else list(s.lessons.all())
        for lesson in s.lesson_list:
            lesson.color = COURSE_COLORS.get(lesson.course, 'gray')
        s.colors = sorted({l.color for l in s.lesson_list})
        if s.due_date:
            s.days_left = (s.due_date - today).days

    attach_block_tests(all_sessions, today)
    for s in all_sessions:
        s.syllabus = class_syllabus(s.due_date or s.start_date)
    current = sessions[0] if sessions else None
    total = all_sessions[-1].number if all_sessions else 0
    legend = [(name, color) for name, color in COURSE_COLORS.items()
              if any(l.course == name for s in all_sessions for l in s.lesson_list)]

    return render(request, 'modules/homework.html', {
        'today': today,
        'current': current,
        'upcoming': sessions[1:],
        'past': past,
        'total_sessions': total,
        'progress_pct': round(100 * current.number / total) if current and total else 0,
        'legend': legend,
    })
