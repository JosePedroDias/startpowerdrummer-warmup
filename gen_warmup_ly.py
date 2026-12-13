#!/usr/bin/env python3
"""Build the starpowerdrummer Daily Warm Up score artifacts from one spec.

Outputs (written next to this script):
  * startpowerdrummer_warmup.ly       — engraved with LilyPond 2.26
    (two \\score blocks: printed layout + MIDI with \\unfoldRepeats)
  * startpowerdrummer_warmup.musicxml — MusicXML 3.1 for MuseScore & friends

LilyPond has no MusicXML export (musicxml2ly only goes MusicXML -> LilyPond),
so both artifacts are generated from the same note-level spec to guarantee
they agree. Transcription was verified against the source PDF (text+vector
layers) and an independent Audiveris OMR run; see AGENTS.md.

Licensing: this build code is MIT-licensed (see LICENSE); the transcribed
exercises encoded in the spec below — and every score file generated from
it — remain the property of their original authors (see NOTICE).

Regenerate with:      python3 gen_warmup_ly.py
Then engrave with:    lilypond -dno-point-and-click startpowerdrummer_warmup.ly
"""

import os
from xml.sax.saxutils import escape

# ---------------------------------------------------------------------------
# Note model
# ---------------------------------------------------------------------------
# dur:      written LilyPond duration token ('4' | '8' | '16' | None=inherit)
# type:     written note type for MusicXML ('quarter' | 'eighth' | '16th')
# grace:    acciaccatura (takes no time, slurred into the following main note)
# stk:      sticking label printed below the note
# acc:      accent articulation (>)
# bstart/bend: beam group edges (beam 1)
# tup:      (actual, normal) time modification, e.g. (3, 2) or (6, 4)
# tup_first/tup_last: tuplet group edges

def N(dur, stk=None, acc=False, bstart=False, bend=False,
      tup=None, tup_first=False, tup_last=False, grace=False):
    return dict(dur=dur, stk=stk, acc=acc, bstart=bstart, bend=bend,
                tup=tup, tup_first=tup_first, tup_last=tup_last, grace=grace)

def flampair(stk, dur, bstart=False):
    """A flam: acciaccatura sn8 + main note labelled like 'l,R'."""
    return [N('8', grace=True), N(dur, stk=stk, bstart=bstart)]

def tup_wrap(notes, actual, normal):
    """Mark a list of notes as one tuplet group."""
    notes[0]['tup_first'] = True
    notes[-1]['tup_last'] = True
    for nd in notes:
        nd['tup'] = (actual, normal)
    return notes

# ---------------------------------------------------------------------------
# The 12 exercises (42 bars total, every exercise is a 2-time repeat)
# ---------------------------------------------------------------------------

def build_ex1():
    bars = []
    for _ in range(3):                                   # m1-3: quarters R L R L
        bars.append([N('4', s) for s in 'RLRL'])
    bar = []
    for s in ['l,R', 'r,L', 'l,R', 'r,L']:               # m4: flams
        bar += flampair(s, '4')
    bars.append(bar)
    return bars

def build_ex2():
    bars = []
    for _ in range(3):                                   # m5-7: quarter triplets
        bar = []
        for g in ('RLR', 'LRL'):
            bar += tup_wrap([N('4', s) for s in g], 3, 2)
        bars.append(bar)
    bar = []                                             # m8: flams in triplets
    for g in (['l,R', 'r,L', 'l,R'], ['r,L', 'l,R', 'r,L']):
        notes = []
        for s in g:
            notes += flampair(s, '4')
        bar += tup_wrap(notes, 3, 2)
    bars.append(bar)
    return bars

def build_ex3():
    bars = []
    for _ in range(3):                                   # m9-11: 8ths, beamed 4+4
        bar = []
        for k, s in enumerate('RLRLRLRL'):
            bar.append(N('8', s, bstart=(k % 4 == 0), bend=(k % 4 == 3)))
        bars.append(bar)
    bar = []                                             # m12: flam taps, pairs
    for f, t in [('l,R', 'R'), ('r,L', 'L'), ('l,R', 'R'), ('r,L', 'L')]:
        bar += flampair(f, '8', bstart=True)
        bar.append(N(None, t, bend=True))
    bars.append(bar)
    return bars

def build_ex4():
    bars = []
    for _ in range(3):                                   # m13-15: 8th triplets
        bar = []
        for g in ('RLR', 'LRL', 'RLR', 'LRL'):
            bar += tup_wrap([N('8', g[0], bstart=True), N('8', g[1]),
                             N('8', g[2], bend=True)], 3, 2)
        bars.append(bar)
    # m16: triplet drags: R l l R | L R R | L r r L | R L L
    g1 = [N('8', 'R', bstart=True), N('16', 'l'), N(None, 'l'), N('8', 'R', bend=True)]
    g2 = [N('8', 'L', bstart=True), N(None, 'R'), N(None, 'R', bend=True)]
    g3 = [N('8', 'L', bstart=True), N('16', 'r'), N(None, 'r'), N('8', 'L', bend=True)]
    g4 = [N('8', 'R', bstart=True), N(None, 'L'), N(None, 'L', bend=True)]
    bars.append(tup_wrap(g1, 3, 2) + tup_wrap(g2, 3, 2) +
                tup_wrap(g3, 3, 2) + tup_wrap(g4, 3, 2))
    return bars

def bar16(stk, accents):
    """One 4/4 bar of 16ths, beamed by beat (4+4+4+4)."""
    assert len(stk) == 16
    bar = []
    for i, s in enumerate(stk):
        j = i % 4
        bar.append(N('16' if j == 0 else None, s, acc=(i in accents),
                     bstart=(j == 0), bend=(j == 3)))
    return bar

def build_ex5():
    return [bar16('RL' * 8, set()) for _ in range(4)]

def build_ex6():
    return [bar16('RLRRLRLLRLRRLRLL', {0, 4, 8, 12}) for _ in range(4)]

EX7 = [('RLRRLRLLRLRRLRLL', {0, 4, 8, 12}),   # m25 paradiddles, accents on beats
       ('RLRRLLRLRRLRLLRR', {0, 6, 10}),      # m26 diddle | RLRR | mirror-diddle
       ('LRLLRLRRLRLLRLRR', {0, 4, 8, 12}),   # m27 inverted paradiddles
       ('LRLLRRLRLLRLRRLL', {0, 6, 10})]      # m28 mirror of m26

def build_ex7():
    return [bar16(s, a) for s, a in EX7]

EX8 = [('RLRRLLRLRRLLRLRR', {0, 6, 12}),      # m29 RLRRLL pattern over the barline
       ('LRLLRRLRLLRRLRLL', {0, 6, 12})]      # m30 mirror

def build_ex8():
    return [bar16(s, a) for s, a in EX8]

def bar24(groups, accents):
    """One 4/4 bar: four \\tuplet 6/4 groups of six 16ths, each beamed."""
    bar, i = [], 0
    for g in groups:
        assert len(g) == 6
        grp = []
        for j, s in enumerate(g):
            grp.append(N('16' if j == 0 else None, s, acc=(i in accents),
                         bstart=(j == 0), bend=(j == 5)))
            i += 1
        bar += tup_wrap(grp, 6, 4)
    return bar

def build_ex9():
    return [bar24(['RLRLRL'] * 4, set()) for _ in range(4)]

EX10_GROUPS = ['R', 'L', 'R', 'R', 'L', 'L']
def build_ex10():
    return [bar24([EX10_GROUPS] * 4, {0, 6, 12, 18}) for _ in range(4)]

EX11 = [(['R','L','R','R','L','L'], ['R','L','R','R','L','L'],
         ['R','L','R','R','L','R'], ['L','L','R','L','R','R']),
        (['L','R','L','L','R','R'], ['L','R','L','L','R','R'],
         ['L','R','L','L','R','L'], ['R','R','L','R','L','L'])]

def build_ex11():
    return [bar24(list(g), {0, 6, 12, 16, 20}) for g in EX11]

EX12 = [(('RLRRLL',) * 4, {0, 6, 12, 18}),
        ((['R','L','R','R','L','R'], ['L','L','R','L','R','R'],
          ['L','R','L','L','R','L'], ['R','R','L','R','L','L']), {0, 4, 8, 12, 16, 20})]

def build_ex12():
    return [bar24(list(g), a) for g, a in EX12]

BUILDERS = [build_ex1, build_ex2, build_ex3, build_ex4, build_ex5,
            build_ex6, build_ex7, build_ex8, build_ex9, build_ex10,
            build_ex11, build_ex12]

# Bars per system (layout): all 4-bar exercises are engraved as two
# systems of 2 bars (fills the pages evenly); the 2-bar exercises
# (ex. 8, 11, 12) are one system each. Four exercises per page -> 3 pages.
SYSTEM_BARS = [[2, 2], [2, 2], [2, 2], [2, 2],   # ex. 1-4
               [2, 2], [2, 2], [2, 2],           # ex. 5-7
               [2],                              # ex. 8
               [2, 2], [2, 2],                   # ex. 9-10
               [2], [2]]                         # ex. 11-12

# ---------------------------------------------------------------------------
# LilyPond emitter (output verified byte-identical across refactors)
# ---------------------------------------------------------------------------

LY_HEADER = r'''\version "2.26.0"

\header {
  title = "starpowerdrummer Daily Warm Up"
  composer = "Billy Hart, Russell Holzman"
  arranger = "Transcribed by A. Hearth and José Pedro Dias"
  source = "youtube.com/watch?v=mgdHvjJ7ljg / hearthsheetmusic.weebly.com/drums.html"
}

% ---------------------------------------------------------------------------
% Notation conventions (as in the source PDF):
%   * every exercise is written as a 2-time repeat (\repeat volta 2)
%   * sticking is printed below the staff:
%       R / L  = full strokes          r / l = grace or soft strokes
%       "l,R"  = flam (left grace into right main), "r,L" = reverse
%   * > = accent marks (source glyphs above the staff in ex. 6-8 and 10-12)
%   * ex. 1-2: quarter notes / quarter-note triplets at 60 bpm
%   * ex. 3-4: eighth notes / eighth-note triplets (bar 4 = flam taps / drags)
%   * ex. 5-8: sixteenth notes (ex. 6 = paradiddles, ex. 7 = displaced
%     paradiddles/diddles, ex. 8 = RLRRLL pattern across the barline)
%   * ex. 9-12: sixteenth-note sextuplets (ex. 10 = RLRRLL "paradiddle-diddle",
%     ex. 11-12 = same pattern morphing into paradiddles, displaced accents)
% ---------------------------------------------------------------------------

% Sticking label below a note (small text, as in the source).
st = #(define-event-function (txt) (string?)
  (make-music 'TextScriptEvent 'direction -1 'text (markup #:small txt)))

#(set-default-paper-size "letter")

'''

def note_ly(nd):
    if nd['grace']:
        return '\\acciaccatura sn8'
    parts = ['sn']
    if nd['dur']:
        parts.append(nd['dur'])
    if nd['acc']:
        parts.append('->')
    if nd['bstart']:
        parts.append('[')
    if nd['stk']:
        parts.append('\\st "%s"' % nd['stk'])
    if nd['bend']:
        parts.append(']')
    return ''.join(parts)

def bar_ly(notes):
    toks = []
    for nd in notes:
        if nd['tup_first']:
            a, n = nd['tup']
            toks.append('\\tuplet %d/%d {' % (a, n))
        toks.append(note_ly(nd))
        if nd['tup_last']:
            toks.append('}')
    return ' '.join(toks)

def emit_lilypond(exercises):
    out = [LY_HEADER]
    out.append('warmup = \\drummode {\n')
    out.append('    \\time 4/4\n    \\tempo 4 = 60\n    \\stemUp\n')
    out.append('    % accents over the beams (not down by the sticking labels)\n')
    out.append('    \\override Staff.Script.direction = #UP\n')
    for idx, (bars, sys_spec) in enumerate(zip(exercises, SYSTEM_BARS), start=1):
        assert sum(sys_spec) == len(bars), f'ex {idx}: {len(bars)} bars vs {sys_spec}'
        system_ends = set()
        acc = 0
        for nb in sys_spec:
            acc += nb
            system_ends.add(acc)
        out.append('    \\textMark \\markup \\bold \\small "EXERCISE %d"\n' % idx)
        out.append('    \\repeat volta 2 {\n')
        body = []
        for i, bar in enumerate(bars, start=1):
            line = '      ' + bar_ly(bar) + ' |'
            if i < len(bars):
                line += ' \\noBreak' if i not in system_ends else ' \\break'
            body.append(line)
        out.append('\n'.join(body))
        # four exercises per page: 1-4 (quarters/eighths), 5-8 (16ths),
        # 9-12 (sextuplets) -> 3 pages
        closer = '\\pageBreak' if idx % 4 == 0 and idx < len(BUILDERS) else '\\break'
        out.append('\n    }\n    %s\n' % closer)
    out.append('}\n\n')
    out.append('\\score {\n  \\new DrumStaff { \\warmup }\n  \\layout { }\n}\n\n')
    out.append('\\score {\n  \\unfoldRepeats \\new DrumStaff { \\warmup }\n  \\midi { }\n}\n')
    return '\n'.join(out)

# ---------------------------------------------------------------------------
# MusicXML 3.1 emitter (divisions=12 makes every tuplet duration integral)
# ---------------------------------------------------------------------------

DIVISIONS = 12
BASE = {'4': DIVISIONS, '8': DIVISIONS // 2, '16': DIVISIONS // 4}
TYPE = {'4': 'quarter', '8': 'eighth', '16': '16th'}
# MuseScore maps unpitched notes by staff position onto GM kit instruments
# (E4 would import as high timbale!). Its own snare-line convention is C5,
# and per-note <instrument> refs pin every note to the Acoustic Snare.
UNPITCHED = ('C', '5')
INSTRUMENT_ID = 'P1-X1'

def beam_groups(bar):
    """Group notes into beam spans (indices into bar)."""
    groups, cur = [], None
    for i, nd in enumerate(bar):
        if nd['grace']:
            continue
        if nd['bstart']:
            cur = [i]
        elif cur is not None:
            cur.append(i)
        if nd['bend'] and cur is not None:
            groups.append(cur)
            cur = None
    return groups

def note_duration(tok, tup):
    base = BASE[tok]
    if tup:
        a, n = tup
        return base * n // a
    return base

def emit_note_xml(nd, tok, beam1=None, beam2=None, slur_stop=False,
                  tup_start=False, tup_stop=False):
    L = ['  <note>']
    if nd['grace']:
        L.append('    <grace slash="yes"/>')
    L.append('    <unpitched>')
    L.append('      <display-step>%s</display-step>' % UNPITCHED[0])
    L.append('      <display-octave>%s</display-octave>' % UNPITCHED[1])
    L.append('    </unpitched>')
    if not nd['grace']:
        L.append('    <duration>%d</duration>' % note_duration(tok, nd['tup']))
    L.append('    <instrument id="%s"/>' % INSTRUMENT_ID)
    L.append('    <voice>1</voice>')
    L.append('    <type>%s</type>' % TYPE[tok])
    if nd['tup'] and not nd['grace']:
        a, n = nd['tup']
        L.append('    <time-modification>')
        L.append('      <actual-notes>%d</actual-notes>' % a)
        L.append('      <normal-notes>%d</normal-notes>' % n)
        L.append('    </time-modification>')
    L.append('    <stem>up</stem>')
    if beam1:
        L.append('    <beam number="1">%s</beam>' % beam1)
    if beam2:
        L.append('    <beam number="2">%s</beam>' % beam2)
    notations = []
    if nd['grace']:
        notations.append('      <slur type="start"/>')
    if slur_stop:
        notations.append('      <slur type="stop"/>')
    if tup_start:
        notations.append('      <tuplet type="start" bracket="no"/>')
    if tup_stop:
        notations.append('      <tuplet type="stop"/>')
    if nd['acc']:
        notations.append('      <articulations>')
        notations.append('        <accent/>')
        notations.append('      </articulations>')
    if notations:
        L.append('    <notations>')
        L.extend(notations)
        L.append('    </notations>')
    if nd['stk']:
        L.append('    <lyric number="1">')
        L.append('      <text>%s</text>' % escape(nd['stk']))
        L.append('    </lyric>')
    L.append('  </note>')
    return L

def emit_measure_xml(num, bar, is_system_start, exercise_label, is_ex_start,
                     is_ex_end, first=False, new_page=False):
    L = ['<measure number="%d">' % num]
    if new_page:
        # start of exercises 5 and 9: new page (four exercises per page)
        L.append('  <print new-page="yes"/>')
    elif is_system_start and num != 1:
        L.append('  <print new-system="yes"/>')
    if is_ex_start:
        L.append('  <barline location="left">')
        L.append('    <bar-style>heavy-light</bar-style>')
        L.append('    <repeat direction="forward"/>')
        L.append('  </barline>')
    if first:
        L.append('  <attributes>')
        L.append('    <divisions>%d</divisions>' % DIVISIONS)
        L.append('    <time>')
        L.append('      <beats>4</beats>')
        L.append('      <beat-type>4</beat-type>')
        L.append('    </time>')
        L.append('    <clef>')
        L.append('      <sign>percussion</sign>')
        L.append('    </clef>')
        L.append('  </attributes>')
    if is_ex_start:
        L.append('  <direction placement="above">')
        L.append('    <direction-type>')
        L.append('      <words font-weight="bold">%s</words>' % escape(exercise_label))
        L.append('    </direction-type>')
        L.append('  </direction>')
    if first:
        L.append('  <direction placement="above">')
        L.append('    <direction-type>')
        L.append('      <metronome parentheses="no">')
        L.append('        <beat-unit>quarter</beat-unit>')
        L.append('        <per-minute>60</per-minute>')
        L.append('      </metronome>')
        L.append('    </direction-type>')
        L.append('    <sound tempo="60"/>')
        L.append('  </direction>')

    groups = beam_groups(bar)
    gpos = {}   # note index -> (group idx, position idx)
    for gi, grp in enumerate(groups):
        for pi, ni in enumerate(grp):
            gpos[ni] = (gi, pi)

    def beam_word(ni):
        gi, pi = gpos[ni]
        grp = groups[gi]
        if pi == 0: return 'begin'
        if pi == len(grp) - 1: return 'end'
        return 'continue'

    # beam 2: runs of 16ths inside a beam group
    b2 = {}
    for gi, grp in enumerate(groups):
        run = []
        for ni in grp:
            if bar[ni]['dur'] == '16' or (bar[ni]['dur'] is None and run):
                run.append(ni)
            else:
                if run: _finish_run(b2, run)
                run = [] if bar[ni]['dur'] != '16' else [ni]
        if run: _finish_run(b2, run)

    prev_grace = False
    cur_tok = None
    pending_tup_start = False
    for i, nd in enumerate(bar):
        if nd['tup_first']:
            pending_tup_start = True
        if nd['grace']:
            L.extend(emit_note_xml(nd, '8'))
            prev_grace = True
            continue
        tok = nd['dur'] or cur_tok
        assert tok, 'inherited duration before any explicit one'
        cur_tok = tok
        slur_stop = prev_grace
        tup_start = pending_tup_start
        pending_tup_start = False
        beam1 = beam_word(i) if i in gpos else None
        beam2 = b2.get(i)
        L.extend(emit_note_xml(nd, tok, beam1=beam1, beam2=beam2,
                               slur_stop=slur_stop, tup_start=tup_start,
                               tup_stop=nd['tup_last']))
        prev_grace = False
    if is_ex_end:
        L.append('  <barline location="right">')
        L.append('    <bar-style>light-heavy</bar-style>')
        L.append('    <repeat direction="backward"/>')
        L.append('  </barline>')
    L.append('</measure>')
    return L

def _finish_run(b2, run):
    for k, ni in enumerate(run):
        b2[ni] = 'begin' if k == 0 else 'end' if k == len(run) - 1 else 'continue'

def emit_musicxml(exercises):
    measures = [b for bars in exercises for b in bars]
    assert len(measures) == 42

    system_starts, ex_starts, ex_ends = set(), set(), set()
    ex_start_list = []
    m = 1
    for bars, spec in zip(exercises, SYSTEM_BARS):
        ex_starts.add(m)
        ex_start_list.append(m)
        for nb in spec:
            system_starts.add(m)
            m += nb
        ex_ends.add(m - 1)

    L = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" '
         '"http://www.musicxml.org/dtds/partwise.dtd">',
         '<score-partwise version="3.1">',
         '  <work>',
         '    <work-title>starpowerdrummer Daily Warm Up</work-title>',
         '  </work>',
         '  <identification>',
         '    <creator type="composer">Billy Hart, Russell Holzman</creator>',
         '    <creator type="arranger">Transcribed by A. Hearth and José Pedro Dias</creator>',
         '    <encoding>',
         '      <software>gen_warmup_ly.py</software>',
         '    </encoding>',
         '  </identification>',
         '  <part-list>',
         '    <score-part id="P1">',
         '      <part-name>Snare Drum</part-name>',
         '      <part-abbreviation>Sn.</part-abbreviation>',
         '      <score-instrument id="P1-X1">',
         '        <instrument-name>Acoustic Snare</instrument-name>',
         '      </score-instrument>',
         '      <midi-instrument id="P1-X1">',
         '        <midi-channel>10</midi-channel>',
         '        <midi-unpitched>38</midi-unpitched>',
         '        <volume>78</volume>',
         '        <pan>0</pan>',
         '      </midi-instrument>',
         '    </score-part>',
         '  </part-list>',
         '  <part id="P1">']

    for num, bar in enumerate(measures, start=1):
        ex_idx, running = 0, 0
        for idx, bars in enumerate(exercises):
            running += len(bars)
            if num <= running:
                ex_idx = idx
                break
        label = 'EXERCISE %d' % (ex_idx + 1)
        new_page = num in ex_starts and ex_start_list.index(num) % 4 == 0
        L.extend(emit_measure_xml(num, bar, num in system_starts, label,
                                  num in ex_starts, num in ex_ends, first=(num == 1),
                                  new_page=new_page))
    L.append('  </part>')
    L.append('</score-partwise>')
    return '\n'.join(L) + '\n'

# ---------------------------------------------------------------------------
# Sanity checks + main
# ---------------------------------------------------------------------------

def verify(exercises):
    mains = graces = accents = lyrics = t32 = t64 = 0
    for bars in exercises:
        for bar in bars:
            total = 0
            cur_tok = None
            for nd in bar:
                if nd['grace']:
                    graces += 1
                    continue
                mains += 1
                tok = nd['dur'] or cur_tok
                assert tok, 'inherited duration before any explicit one'
                cur_tok = tok
                total += note_duration(tok, nd['tup'])
                if nd['acc']: accents += 1
                if nd['stk']: lyrics += 1
                if nd['tup_last']:
                    if nd['tup'] == (3, 2): t32 += 1
                    elif nd['tup'] == (6, 4): t64 += 1
            assert total == 4 * DIVISIONS, f'bar sums to {total}, want {4 * DIVISIONS}'
    assert (mains, graces, accents, lyrics, t32, t64) == (634, 14, 72, 634, 24, 48), \
        (mains, graces, accents, lyrics, t32, t64)
    return dict(measures=sum(len(b) for b in exercises), notes=mains + graces,
                graces=graces, accents=accents, lyrics=lyrics,
                tuplet3=t32, tuplet6=t64)

def main():
    outdir = os.path.dirname(os.path.abspath(__file__))
    exercises = [b() for b in BUILDERS]
    stats = verify(exercises)

    # render fully before opening any output file, so a failed assert can
    # never truncate an existing artifact
    ly_text = emit_lilypond(exercises)
    xml_text = emit_musicxml(exercises)

    ly_path = os.path.join(outdir, 'startpowerdrummer_warmup.ly')
    with open(ly_path, 'w') as f:
        f.write(ly_text)
    xml_path = os.path.join(outdir, 'startpowerdrummer_warmup.musicxml')
    with open(xml_path, 'w') as f:
        f.write(xml_text)

    print('wrote %s' % ly_path)
    print('wrote %s' % xml_path)
    print('verified: %(measures)d measures, %(notes)d notes '
          '(%(graces)d graces), %(accents)d accents, %(lyrics)d sticking labels, '
          '%(tuplet3)d triplet + %(tuplet6)d sextuplet groups' % stats)

if __name__ == '__main__':
    main()
