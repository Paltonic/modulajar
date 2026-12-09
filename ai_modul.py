"""ai_modul.py — Merged core for Modul Ajar (Claude prompt builder + CP + normaliser)."""
import json
import re

from cp_kurikulum import CP_SUBJECTS, expand_cp_by_phase

# =========================================================
# CONSTANTS
# =========================================================
INQUIRY_STAGES = [
    "Tuning In", "Finding Out", "Sorting Out",
    "Going Further", "Making Conclusions", "Taking Actions",
]

STAGE_ALIASES = {
    "tuning in": "Tuning In",
    "finding out": "Finding Out",
    "sorting out": "Sorting Out",
    "going further": "Going Further",
    "making conclusions": "Making Conclusions",
    "making conclusion": "Making Conclusions",
    "making-conclusion": "Making Conclusions",
    "taking actions": "Taking Actions",
    "taking action": "Taking Actions",
}

BLOOM_LEVELS = [
    "Mengingat", "Memahami", "Menerapkan",
    "Menganalisis", "Mengevaluasi", "Mencipta",
]

_BASE_SUBJECTS = ["Health and Physical Education", "Computer Science", "Mathematics", "Japanese", "Sociology"]
SUBJECTS = _BASE_SUBJECTS + [s for s in CP_SUBJECTS if s not in _BASE_SUBJECTS]

NAKAMURA_PROFILE = [
    "Keimanan dan Ketakwaan terhadap Tuhan Yang Maha Esa",
    "Kewargaan", "Penalaran Kritis", "Kreativitas",
    "Kolaborasi", "Kemandirian", "Kesejahteraan", "Komunikasi",
]
NAKAMURA_LIST_STR = " | ".join(NAKAMURA_PROFILE)

KIRITSU_OPENING = (
    "1. Kiritsu (起立): Students stand up and greet the teacher in Japanese.\n"
    "2. Rei (礼): Students bow together.\n"
    "3. Chakuseki (着席): Students sit down, ready to learn."
)
KIRITSU_CLOSING = (
    "1. Kiritsu (起立): Students stand up.\n"
    "2. Rei (礼): Students bow and thank the teacher.\n"
    "3. Chakuseki (着席) or dismissal: Students sit down / leave politely."
)

REFLECTION_TAGS = ("Meaningful", "Joyful", "Mindful")

# =========================================================
# CP_GRAPH — CP resmi Kurikulum 2025 (SK BSKAP 046/H/KR/2025), lihat cp_kurikulum.py.
# Pengecualian: Japanese Fase D/E memakai CP sekolah karena CP resmi hanya ada untuk Fase F.
# =========================================================
CP_GRAPH = expand_cp_by_phase()


def get_cp(phase, class_level, subject):
    key = (
        str(phase).strip().upper(),
        str(class_level).strip().upper(),
        str(subject).strip(),
    )
    return list(CP_GRAPH.get(key, []))


def _parse_json(text: str):
    s = (text or "").strip()
    m = re.search(r"```(?:json)?\s*(.*?)```", s, re.S)
    if m:
        s = m.group(1).strip()
    else:
        start = s.find("{")
        end = s.rfind("}")
        if start != -1 and end != -1 and end > start:
            s = s[start:end + 1]
    return json.loads(s)


CP_PROMPT_TEMPLATE = """
# ... (Prompt CP tidak berubah) ...
"""

def build_cp_prompt(subject, class_level, phase, duration, term, meetings, reference_text=""):
    pass


def _normalize_cp(data):
    pass


# =========================================================
# MODUL AJAR PROMPT
# =========================================================
PROMPT_TEMPLATE = """You are an experienced curriculum designer at Nakamura School.
Your pedagogical framework is the **Cambridge International Curriculum**
(Cambridge Lower Secondary / IGCSE standards), aligned with the Indonesian
Kurikulum Merdeka framework. Use Cambridge terminology: learning objectives,
success criteria, active learning, differentiation, formative assessment
and real-world application.

⚠️ CRITICAL LANGUAGE REQUIREMENT ⚠️
ALL narrative values in the output JSON MUST be written in **Cambridge English
(British English)**, formal academic register, as used in Cambridge International
Schools. Do NOT use Bahasa Indonesia for any narrative field.
**EXCEPTION:** the "jp" field in key_vocabulary MUST be Japanese (Kanji / Kana)
and "romaji" MUST be Romaji. Field names in the schema remain EXACTLY as shown.

=== REFERENCE DOCUMENT ===
{reference_text}

=== FIXED CONTEXT ===
Teacher           : {teacher}
Subject           : {subject}
Class / Phase     : {class_level} / Fase {phase}
Duration          : {duration}
Term / Semester   : {term}

=== MEETINGS & TOPICS ===
{meetings_input}

=== CAPAIAN PEMBELAJARAN (CP) — PROVIDED BY TEACHER ===
{cp_block}

=== YOUR TASKS ===
1. Align all activities with the Cambridge curriculum and the reference document.
2. INFER Prior Knowledge, Key Vocabulary, Guiding Questions and Learning Objectives.
3. Design ACTIVE, student-centred, inquiry-based activities.
4. The "Tuning In" stage MUST begin with the Kiritsu Rei routine.
5. CHOOSE specific numbered activity points (1, 2, 3, etc.) inside the "activity" 
   fields that best represent Meaningful, Joyful, and Mindful learning.
   - Prefix those chosen points DIRECTLY with [Meaningful], [Joyful], or [Mindful].
   - Do NOT create separate lines at the bottom. Integrate the tags into the actual activities.
   - You do not need to tag every single point, just pick the most relevant ones.

=== SCHEMA (STRICT — follow exactly) ===
{{
  "learning_outcomes": "",
  "prior_knowledge":     ["..."],
  "guiding_questions":   ["..."],
  "enduring_understanding": "...",
  "key_vocabulary": [ {{"jp": "...", "romaji": "...", "arti": "..."}} ],
  "resources_materials": ["..."],
  "subject_integration": {{ "subjects": [{{"subject": "...", "connection": "...", "daily_life": "..."}}] }},
  "character_building": {{ "Keimanan...": "...", "Kewargaan": "...", "Penalaran Kritis": "...", "Kreativitas": "...", "Kolaborasi": "...", "Kemandirian": "...", "Kesejahteraan": "...", "Komunikasi": "..." }},
  "meetings": [
     {{
       "number": 1,
       "topic": "Topic of meeting 1",
       "level": "Cognitive level",
       "day_date": "<exact copy of the Date given for this meeting>",
       "objectives": ["By the end...", "By the end...", "By the end..."],
       "stages": [
         {{"stage": "Tuning In",         "activity": "{kiritsu_opening}\\n4. [Joyful] Teacher shows a short video...\\n5. [Mindful] Students ask critical questions...", "values": "<ONE dimension OR hyphen>"}},
         {{"stage": "Finding Out",        "activity": "1. [Meaningful] Students read the material...\\n2. [Joyful] Students work in groups...\\n3. Students collect data...", "values": "<ONE dimension OR hyphen>"}},
         {{"stage": "Sorting Out",        "activity": "1. [Mindful] Students classify the data...\\n2. Students discuss...\\n3. Students draft...", "values": "<ONE dimension OR hyphen>"}},
         {{"stage": "Going Further",      "activity": "1. [Meaningful] Students investigate...\\n2. [Joyful] Students solve a game-based challenge...\\n3. Students extend...", "values": "<ONE dimension OR hyphen>"}},
         {{"stage": "Making Conclusions", "activity": "1. [Mindful] Students present and evaluate...\\n2. Students reflect...\\n3. Students summarise...", "values": "<ONE dimension OR hyphen>"}},
         {{"stage": "Taking Actions",     "activity": "1. [Meaningful] Students apply the concept to their daily life...\\n2. Students share...\\n3. Students commit...", "values": "<ONE dimension OR hyphen>"}}
       ],
       "assessment_reflection": "Formative: ... OR Reflection: [Questions] \\n\\nClosing routine:\\n{kiritsu_closing}"
     }}
  ]
}}

=== RULES ===
- Output valid JSON only, NO markdown fences.
- British English spelling is MANDATORY.
- "learning_outcomes" MUST be an EMPTY STRING "".
- Each meeting MUST have EXACTLY 3 learning objectives.
- Tag Integration: You MUST embed "[Meaningful]", "[Joyful]", or "[Mindful]" at the 
  START of selected activity numbers. 
  Example: "1. [Meaningful] Students compare two approaches..."
  Do NOT add unnumbered lines at the end of the activity text.
- The FIRST activity of "Tuning In" MUST be the Kiritsu opening routine.
- "values" MUST be EXACTLY ONE dimension from: {nakamura_list} OR "-"
- The "meetings" array MUST contain EXACTLY {n_meetings} object(s).

- ASSESSMENT & REFLECTION RULES PER MEETING:
  1. For Meeting 1 to {n_meetings_minus_1}: 
     - Use EITHER "Formative: [description of observation/checklist] + Closing routine:\n{kiritsu_closing}"
     - OR "Reflection: [1-2 questions asked to students] + Closing routine:\n{kiritsu_closing}"
  2. For the LAST meeting (Meeting {n_meetings}): 
     - Use "Summative: [description of final practical/written assessment] + Closing Meeting:\n{kiritsu_closing}". 
     - DO NOT use Formative or Reflection for this final meeting.
"""


def build_modul_prompt(teacher, subject, class_level, phase, duration, term,
                       meetings, reference_text="", cp_list=None):
    meetings_str = ""
    for m in meetings:
        date_str = m.get("date") or "TBD"
        meetings_str += (
            f"- Meeting {m['number']}: Date = {date_str} | "
            f"Topic = {m['topic']} | Level = {m['level']}\n"
        )

    cp_list = cp_list or []
    cp_block = (
        "\n".join(f"{i+1}. {cp}" for i, cp in enumerate(cp_list))
        if cp_list else "(No CP provided — infer from topics)"
    )

    ref = reference_text[:6000] if reference_text else "(No document provided)"
    n_meetings = len(meetings)
    n_meetings_minus_1 = max(1, n_meetings - 1)
    
    return PROMPT_TEMPLATE.format(
        teacher=teacher, subject=subject, class_level=class_level,
        phase=phase, duration=duration, term=term,
        meetings_input=meetings_str, reference_text=ref,
        cp_block=cp_block,
        n_meetings=n_meetings,
        n_meetings_minus_1=n_meetings_minus_1,
        nakamura_list=NAKAMURA_LIST_STR,
        kiritsu_opening=KIRITSU_OPENING,
        kiritsu_closing=KIRITSU_CLOSING,
    )


# =========================================================
# NORMALISER 
# =========================================================
def _as_list(v):
    if v is None:
        return []
    if isinstance(v, (list, tuple)):
        return [str(x).strip() for x in v if str(x).strip()]
    s = str(v).strip()
    return [s] if s else []


def _as_text(v, default="-"):
    if v is None:
        return default
    if isinstance(v, str):
        s = v.strip()
        return s if s else default
    if isinstance(v, (list, tuple)):
        lines = []
        for item in v:
            if isinstance(item, (dict, list, tuple)):
                sub = _as_text(item, default="")
                if sub:
                    lines.append(f"- {sub}")
            else:
                s = str(item).strip()
                if s:
                    lines.append(f"- {s}")
        return "\n".join(lines) if lines else default
    if isinstance(v, dict):
        lines = [f"- {k}: {_as_text(val)}" for k, val in v.items()]
        return "\n".join(lines) if lines else default
    s = str(v).strip()
    return s if s else default


def _coerce_value(v):
    if v is None:
        return "-"
    if isinstance(v, (list, tuple)):
        v = " ".join(str(x) for x in v)
    elif isinstance(v, dict):
        v = " ".join(str(x) for x in v.values())
    v = str(v).strip()
    if not v:
        return "-"
    if v in NAKAMURA_PROFILE:
        return v
    low = v.lower()
    for dim in NAKAMURA_PROFILE:
        if dim.lower() in low or low in dim.lower():
            return dim
    keywords = {
        "kolaborasi": "Kolaborasi", "kelompok": "Kolaborasi", "diskusi": "Kolaborasi",
        "kritis": "Penalaran Kritis", "analis": "Penalaran Kritis",
        "kreatif": "Kreativitas", "karya": "Kreativitas",
        "mandiri": "Kemandirian", "sendiri": "Kemandirian",
        "komunikasi": "Komunikasi", "presentasi": "Komunikasi",
        "kewargaan": "Kewargaan", "sopan": "Kewargaan",
        "sejahtera": "Kesejahteraan", "refleksi": "Kesejahteraan",
        "tuhan": "Keimanan dan Ketakwaan terhadap Tuhan Yang Maha Esa",
        "iman": "Keimanan dan Ketakwaan terhadap Tuhan Yang Maha Esa",
    }
    for kw, dim in keywords.items():
        if kw in low:
            return dim
    return "-"


def _normalize_subject_integration(si):
    if isinstance(si, dict):
        subjects_raw = si.get("subjects") or []
    elif isinstance(si, str) and si.strip():
        subjects_raw = [{"subject": "General", "connection": si.strip(), "daily_life": "-"}]
    else:
        subjects_raw = []
    subjects = []
    for s in subjects_raw:
        if isinstance(s, dict):
            subjects.append({
                "subject": _as_text(s.get("subject"), "-"),
                "connection": _as_text(s.get("connection"), "-"),
                "daily_life": _as_text(s.get("daily_life"), "-"),
            })
        elif isinstance(s, str) and s.strip():
            subjects.append({"subject": s.strip(), "connection": "-", "daily_life": "-"})
    return {"subjects": subjects}


def _fix_numbering(text: str) -> str:
    return re.sub(r'(?<!\n)\s*(\d+)[\.\)]\s+', r'\n\1. ', text).strip()


def _normalize(data, meetings_input):
    d = data if isinstance(data, dict) else {}

    cb_raw = d.get("character_building") or {}
    if not isinstance(cb_raw, dict):
        cb_raw = {}
    cb = {dim: _as_text(cb_raw.get(dim), "-") for dim in NAKAMURA_PROFILE}

    meetings_raw = d.get("meetings") or []
    if not isinstance(meetings_raw, list):
        meetings_raw = []

    normalized_meetings = []
    for i, m_in in enumerate(meetings_input):
        src = meetings_raw[i] if i < len(meetings_raw) and isinstance(meetings_raw[i], dict) else {}
        stages_raw = src.get("stages") or []
        if not isinstance(stages_raw, list):
            stages_raw = []

        by_name = {}
        for s in stages_raw:
            if not isinstance(s, dict):
                continue
            raw_name = str(s.get("stage", "")).strip()
            canon = STAGE_ALIASES.get(raw_name.lower(), raw_name)
            if canon in INQUIRY_STAGES:
                by_name[canon] = s

        stages = []
        for sname in INQUIRY_STAGES:
            s = by_name.get(sname, {})
            act_text = _fix_numbering(_as_text(s.get("activity"), "-"))
            stages.append({
                "stage": sname,
                "activity": act_text,
                "values": _coerce_value(s.get("values")),
            })

        objs = _as_list(src.get("objectives"))
        while len(objs) < 3:
            objs.append("-")
            
        # Ambil assessment per meeting (fallback ke root jika AI salah naruh)
        ar_text = _fix_numbering(_as_text(src.get("assessment_reflection") or d.get("assessment_reflection"), "-"))

        normalized_meetings.append({
            "number": int(src.get("number") or (i + 1)),
            "topic": _as_text(src.get("topic"), m_in.get("topic", "-")),
            "level": _as_text(src.get("level"), m_in.get("level", "-")),
            "day_date": _as_text(src.get("day_date") or src.get("date"), m_in.get("date") or "TBD"),
            "objectives": objs,
            "stages": stages,
            "assessment_reflection": ar_text,
        })

    kv_raw = d.get("key_vocabulary") or []
    if isinstance(kv_raw, str):
        kv_raw = [kv_raw]
    if not isinstance(kv_raw, list):
        kv_raw = []
    kv = []
    for item in kv_raw:
        if isinstance(item, dict):
            kv.append({
                "jp": _as_text(item.get("jp") or item.get("word") or item.get("term"), ""),
                "romaji": _as_text(item.get("romaji") or item.get("pronunciation"), ""),
                "arti": _as_text(item.get("arti") or item.get("meaning"), ""),
            })
        else:
            kv.append({"jp": _as_text(item, ""), "romaji": "", "arti": ""})

    # Global assessment_reflection (bisa kosong jika semua sudah per-meeting)
    global_ar_text = _fix_numbering(_as_text(d.get("assessment_reflection"), "-"))

    return {
        "learning_outcomes": "",
        "prior_knowledge": _as_list(d.get("prior_knowledge")) or ["-"],
        "guiding_questions": _as_list(d.get("guiding_questions")) or ["-"],
        "enduring_understanding": _as_text(d.get("enduring_understanding"), "-"),
        "key_vocabulary": kv,
        "resources_materials": _as_list(d.get("resources_materials")) or ["-"],
        "subject_integration": _normalize_subject_integration(d.get("subject_integration")),
        "character_building": cb,
        "meetings": normalized_meetings,
        "assessment_reflection": global_ar_text,
    }