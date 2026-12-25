'use strict';
// Globals injected by quiz.html:
//   NOTES_API_URL  — e.g. /module/1/notes/
//   CSRF_TOKEN     — Django CSRF token

const noteDetailUrl = id => `${NOTES_API_URL}${id}/`;

// ── YouTube / video embed helper ──────────────────────────────

function youtubeEmbedUrl(url) {
  const m = url.match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|embed\/)|youtu\.be\/)([A-Za-z0-9_-]{11})/);
  return m ? `https://www.youtube.com/embed/${m[1]}` : null;
}

// ── API helpers ──────────────────────────────────────────────

async function apiFetch(url, options = {}) {
  const r = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': CSRF_TOKEN,
      ...options.headers,
    },
    ...options,
  });
  if (!r.ok) throw new Error(`Request failed (${r.status})`);
  return r.json();
}

const fetchNotes = lessonId =>
  apiFetch(`${NOTES_API_URL}?lesson_id=${lessonId}`, { headers: { 'X-CSRFToken': CSRF_TOKEN } })
    .then(d => d.notes);

const createNote = (lessonId, itemNumber, author, content, imageData, videoUrl) =>
  apiFetch(NOTES_API_URL, {
    method: 'POST',
    body: JSON.stringify({
      lesson_id: lessonId, item_number: itemNumber,
      author, content, image_data: imageData, video_url: videoUrl,
    }),
  });

const updateNote = (noteId, author, content, imageData, videoUrl) =>
  apiFetch(noteDetailUrl(noteId), {
    method: 'PATCH',
    body: JSON.stringify({ author, content, image_data: imageData, video_url: videoUrl }),
  });

const deleteNote = noteId =>
  apiFetch(noteDetailUrl(noteId), { method: 'DELETE' });

// ── DOM helpers ──────────────────────────────────────────────

function makeBtn(label, cls = '') {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = `note-btn${cls ? ' ' + cls : ''}`;
  b.textContent = label;
  return b;
}

function makeInput(placeholder, value = '', type = 'text') {
  const el = document.createElement('input');
  el.type = type;
  el.className = 'note-input';
  el.placeholder = placeholder;
  el.value = value;
  return el;
}

function makeTextarea(placeholder, value = '') {
  const el = document.createElement('textarea');
  el.className = 'note-textarea';
  el.placeholder = placeholder;
  el.value = value;
  el.rows = 3;
  return el;
}

// ── Image picker component ───────────────────────────────────

function makeImagePicker(initialDataUrl = '') {
  let currentDataUrl = initialDataUrl;

  const wrap = document.createElement('div');
  wrap.className = 'note-image-picker';

  const fileId = 'note-img-' + Math.random().toString(36).slice(2);
  const fileInput = document.createElement('input');
  fileInput.type = 'file';
  fileInput.accept = 'image/*';
  fileInput.id = fileId;
  fileInput.className = 'note-file-input';

  const fileLabel = document.createElement('label');
  fileLabel.htmlFor = fileId;
  fileLabel.className = 'note-file-label';
  fileLabel.textContent = initialDataUrl ? '📷 Replace image' : '📷 Add image';

  const preview = document.createElement('img');
  preview.className = 'note-img-preview';
  preview.hidden = !initialDataUrl;
  if (initialDataUrl) preview.src = initialDataUrl;

  const clearBtn = makeBtn('✕ Remove image', 'note-btn-danger note-clear-img');
  clearBtn.hidden = !initialDataUrl;

  fileInput.addEventListener('change', () => {
    const file = fileInput.files[0];
    if (!file) return;
    if (file.size > 3 * 1024 * 1024) {
      alert('Image too large (max 3 MB). Please choose a smaller one.');
      fileInput.value = '';
      return;
    }
    const reader = new FileReader();
    reader.onload = e => {
      currentDataUrl = e.target.result;
      preview.src = currentDataUrl;
      preview.hidden = false;
      fileLabel.textContent = '📷 Replace image';
      clearBtn.hidden = false;
    };
    reader.readAsDataURL(file);
  });

  clearBtn.addEventListener('click', () => {
    currentDataUrl = '';
    preview.hidden = true;
    preview.src = '';
    fileInput.value = '';
    fileLabel.textContent = '📷 Add image';
    clearBtn.hidden = true;
  });

  wrap.appendChild(fileInput);
  wrap.appendChild(fileLabel);
  wrap.appendChild(preview);
  wrap.appendChild(clearBtn);

  return { el: wrap, getDataUrl: () => currentDataUrl };
}

// ── Note card ────────────────────────────────────────────────

function makeNoteCard(note, lessonId, section) {
  const card = document.createElement('div');
  card.className = 'note-card';
  card.dataset.noteId = note.id;

  const meta = document.createElement('div');
  meta.className = 'note-meta';
  meta.textContent = note.author || 'Anonymous';

  const body = document.createElement('div');
  body.className = 'note-body';
  body.textContent = note.content;

  card.appendChild(meta);
  card.appendChild(body);

  if (note.image_data) {
    const img = document.createElement('img');
    img.src = note.image_data;
    img.className = 'note-attachment-img';
    card.appendChild(img);
  }

  if (note.video_url) {
    const embedUrl = youtubeEmbedUrl(note.video_url);
    if (embedUrl) {
      const iframe = document.createElement('iframe');
      iframe.src = embedUrl;
      iframe.className = 'note-video-embed';
      iframe.setAttribute('allowfullscreen', '');
      iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      card.appendChild(iframe);
    } else {
      const a = document.createElement('a');
      a.href = note.video_url;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.className = 'note-video-link';
      a.textContent = '▶ Watch video';
      card.appendChild(a);
    }
  }

  const actions = document.createElement('div');
  actions.className = 'note-actions';

  const editBtn = makeBtn('Edit');
  editBtn.addEventListener('click', () => switchToEditForm(card, note, section));

  const delBtn = makeBtn('Delete', 'note-btn-danger');
  delBtn.addEventListener('click', async () => {
    if (!confirm('Delete this note?')) return;
    try {
      await deleteNote(note.id);
      await refreshSection(section);
    } catch (e) {
      alert('Could not delete: ' + e.message);
    }
  });

  actions.appendChild(editBtn);
  actions.appendChild(delBtn);
  card.appendChild(actions);
  return card;
}

// ── Edit form ────────────────────────────────────────────────

function switchToEditForm(card, note, section) {
  card.innerHTML = '';

  const nameInput = makeInput('Your name (optional)', note.author || '');
  const textarea = makeTextarea('Edit your note…', note.content);
  const imagePicker = makeImagePicker(note.image_data || '');
  const videoInput = makeInput('YouTube or video URL (optional)', note.video_url || '', 'url');

  const btns = document.createElement('div');
  btns.className = 'note-form-actions';

  const saveBtn = makeBtn('Save', 'note-btn-primary');
  saveBtn.addEventListener('click', async () => {
    const content = textarea.value.trim();
    if (!content) { textarea.focus(); return; }
    saveBtn.disabled = true;
    try {
      await updateNote(
        note.id,
        nameInput.value.trim(),
        content,
        imagePicker.getDataUrl(),
        videoInput.value.trim(),
      );
      await refreshSection(section);
    } catch (e) {
      alert('Could not save: ' + e.message);
      saveBtn.disabled = false;
    }
  });

  const cancelBtn = makeBtn('Cancel');
  cancelBtn.addEventListener('click', () => refreshSection(section));

  btns.appendChild(cancelBtn);
  btns.appendChild(saveBtn);
  card.appendChild(nameInput);
  card.appendChild(textarea);
  card.appendChild(imagePicker.el);
  card.appendChild(videoInput);
  card.appendChild(btns);
}

// ── Add form ─────────────────────────────────────────────────

function makeAddForm(lessonId, itemNumber, section) {
  const wrapper = document.createElement('div');
  wrapper.className = 'add-note-wrapper';

  const addBtn = makeBtn('+ Add a note', 'add-note-btn');

  const form = document.createElement('div');
  form.className = 'add-note-form';
  form.hidden = true;

  const nameInput = makeInput('Your name (optional)');
  const textarea = makeTextarea('Write your note here…');
  const imagePicker = makeImagePicker();
  const videoInput = makeInput('YouTube or video URL (optional)', '', 'url');

  const btns = document.createElement('div');
  btns.className = 'note-form-actions';

  const saveBtn = makeBtn('Save note', 'note-btn-primary');
  saveBtn.addEventListener('click', async () => {
    const content = textarea.value.trim();
    if (!content) { textarea.focus(); return; }
    saveBtn.disabled = true;
    try {
      await createNote(
        lessonId, itemNumber,
        nameInput.value.trim(),
        content,
        imagePicker.getDataUrl(),
        videoInput.value.trim(),
      );
      await refreshSection(section);
    } catch (e) {
      alert('Could not save: ' + e.message);
      saveBtn.disabled = false;
    }
  });

  const cancelBtn = makeBtn('Cancel');
  cancelBtn.addEventListener('click', () => {
    form.hidden = true;
    addBtn.hidden = false;
    textarea.value = '';
    nameInput.value = '';
    videoInput.value = '';
  });

  addBtn.addEventListener('click', () => {
    addBtn.hidden = true;
    form.hidden = false;
    textarea.focus();
  });

  btns.appendChild(cancelBtn);
  btns.appendChild(saveBtn);
  form.appendChild(nameInput);
  form.appendChild(textarea);
  form.appendChild(imagePicker.el);
  form.appendChild(videoInput);
  form.appendChild(btns);
  wrapper.appendChild(addBtn);
  wrapper.appendChild(form);
  return wrapper;
}

// ── Render & refresh ─────────────────────────────────────────

function attachNotesToItems(section, notes) {
  const lessonId = section.dataset.lessonId;
  const items = section.querySelectorAll('.spotlight-item');

  items.forEach((item, idx) => {
    const itemNumber = idx + 1;
    const itemNotes = notes.filter(n => n.item_number === itemNumber);

    item.querySelector('.item-notes')?.remove();

    const notesDiv = document.createElement('div');
    notesDiv.className = 'item-notes';

    if (itemNotes.length > 0) {
      const divider = document.createElement('div');
      divider.className = 'notes-divider';
      divider.textContent = `Class Notes (${itemNotes.length})`;
      notesDiv.appendChild(divider);
      itemNotes.forEach(note => notesDiv.appendChild(makeNoteCard(note, lessonId, section)));
    }

    notesDiv.appendChild(makeAddForm(lessonId, itemNumber, section));
    item.appendChild(notesDiv);
  });
}

async function refreshSection(section) {
  try {
    const notes = await fetchNotes(section.dataset.lessonId);
    attachNotesToItems(section, notes);
  } catch (e) {
    console.error('Notes error:', e);
  }
}

// ── Init ─────────────────────────────────────────────────────

const initializedLessons = new Set();

function initVisibleLesson() {
  const select = document.getElementById('spotlightLessonSelect');
  if (!select) return;
  const section = document.getElementById('spotlight-lesson-' + select.value);
  if (!section) return;
  const lessonId = section.dataset.lessonId;
  if (!lessonId || initializedLessons.has(lessonId)) return;
  initializedLessons.add(lessonId);
  refreshSection(section);
}

document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('spotlightTab')?.addEventListener('click', () => setTimeout(initVisibleLesson, 0));
  document.getElementById('spotlightLessonSelect')?.addEventListener('change', () => setTimeout(initVisibleLesson, 0));
});
