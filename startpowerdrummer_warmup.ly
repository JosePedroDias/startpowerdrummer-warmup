\version "2.26.0"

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


warmup = \drummode {

    \time 4/4
    \tempo 4 = 60
    \stemUp

    % accents over the beams (not down by the sticking labels)

    \override Staff.Script.direction = #UP

    \textMark \markup \bold \small "EXERCISE 1"

    \repeat volta 2 {

      sn4\st "R" sn4\st "L" sn4\st "R" sn4\st "L" | \noBreak
      sn4\st "R" sn4\st "L" sn4\st "R" sn4\st "L" | \break
      sn4\st "R" sn4\st "L" sn4\st "R" sn4\st "L" | \noBreak
      \acciaccatura sn8 sn4\st "l,R" \acciaccatura sn8 sn4\st "r,L" \acciaccatura sn8 sn4\st "l,R" \acciaccatura sn8 sn4\st "r,L" |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 2"

    \repeat volta 2 {

      \tuplet 3/2 { sn4\st "R" sn4\st "L" sn4\st "R" } \tuplet 3/2 { sn4\st "L" sn4\st "R" sn4\st "L" } | \noBreak
      \tuplet 3/2 { sn4\st "R" sn4\st "L" sn4\st "R" } \tuplet 3/2 { sn4\st "L" sn4\st "R" sn4\st "L" } | \break
      \tuplet 3/2 { sn4\st "R" sn4\st "L" sn4\st "R" } \tuplet 3/2 { sn4\st "L" sn4\st "R" sn4\st "L" } | \noBreak
      \tuplet 3/2 { \acciaccatura sn8 sn4\st "l,R" \acciaccatura sn8 sn4\st "r,L" \acciaccatura sn8 sn4\st "l,R" } \tuplet 3/2 { \acciaccatura sn8 sn4\st "r,L" \acciaccatura sn8 sn4\st "l,R" \acciaccatura sn8 sn4\st "r,L" } |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 3"

    \repeat volta 2 {

      sn8[\st "R" sn8\st "L" sn8\st "R" sn8\st "L"] sn8[\st "R" sn8\st "L" sn8\st "R" sn8\st "L"] | \noBreak
      sn8[\st "R" sn8\st "L" sn8\st "R" sn8\st "L"] sn8[\st "R" sn8\st "L" sn8\st "R" sn8\st "L"] | \break
      sn8[\st "R" sn8\st "L" sn8\st "R" sn8\st "L"] sn8[\st "R" sn8\st "L" sn8\st "R" sn8\st "L"] | \noBreak
      \acciaccatura sn8 sn8[\st "l,R" sn\st "R"] \acciaccatura sn8 sn8[\st "r,L" sn\st "L"] \acciaccatura sn8 sn8[\st "l,R" sn\st "R"] \acciaccatura sn8 sn8[\st "r,L" sn\st "L"] |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 4"

    \repeat volta 2 {

      \tuplet 3/2 { sn8[\st "R" sn8\st "L" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn8\st "R" sn8\st "L"] } \tuplet 3/2 { sn8[\st "R" sn8\st "L" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn8\st "R" sn8\st "L"] } | \noBreak
      \tuplet 3/2 { sn8[\st "R" sn8\st "L" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn8\st "R" sn8\st "L"] } \tuplet 3/2 { sn8[\st "R" sn8\st "L" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn8\st "R" sn8\st "L"] } | \break
      \tuplet 3/2 { sn8[\st "R" sn8\st "L" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn8\st "R" sn8\st "L"] } \tuplet 3/2 { sn8[\st "R" sn8\st "L" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn8\st "R" sn8\st "L"] } | \noBreak
      \tuplet 3/2 { sn8[\st "R" sn16\st "l" sn\st "l" sn8\st "R"] } \tuplet 3/2 { sn8[\st "L" sn\st "R" sn\st "R"] } \tuplet 3/2 { sn8[\st "L" sn16\st "r" sn\st "r" sn8\st "L"] } \tuplet 3/2 { sn8[\st "R" sn\st "L" sn\st "L"] } |

    }
    \pageBreak

    \textMark \markup \bold \small "EXERCISE 5"

    \repeat volta 2 {

      sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] | \noBreak
      sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] | \break
      sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] | \noBreak
      sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] sn16[\st "R" sn\st "L" sn\st "R" sn\st "L"] |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 6"

    \repeat volta 2 {

      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] | \noBreak
      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] | \break
      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] | \noBreak
      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 7"

    \repeat volta 2 {

      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] | \noBreak
      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16[\st "L" sn\st "L" sn->\st "R" sn\st "L"] sn16[\st "R" sn\st "R" sn->\st "L" sn\st "R"] sn16[\st "L" sn\st "L" sn\st "R" sn\st "R"] | \break
      sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] | \noBreak
      sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16[\st "R" sn\st "R" sn->\st "L" sn\st "R"] sn16[\st "L" sn\st "L" sn->\st "R" sn\st "L"] sn16[\st "R" sn\st "R" sn\st "L" sn\st "L"] |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 8"

    \repeat volta 2 {

      sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] sn16[\st "L" sn\st "L" sn->\st "R" sn\st "L"] sn16[\st "R" sn\st "R" sn\st "L" sn\st "L"] sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R"] | \noBreak
      sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] sn16[\st "R" sn\st "R" sn->\st "L" sn\st "R"] sn16[\st "L" sn\st "L" sn\st "R" sn\st "R"] sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L"] |

    }
    \pageBreak

    \textMark \markup \bold \small "EXERCISE 9"

    \repeat volta 2 {

      \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } | \noBreak
      \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } | \break
      \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } | \noBreak
      \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "L" sn\st "R" sn\st "L" sn\st "R" sn\st "L"] } |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 10"

    \repeat volta 2 {

      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } | \noBreak
      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } | \break
      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } | \noBreak
      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 11"

    \repeat volta 2 {

      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn->\st "L" sn\st "R"] } \tuplet 6/4 { sn16[\st "L" sn\st "L" sn->\st "R" sn\st "L" sn\st "R" sn\st "R"] } | \noBreak
      \tuplet 6/4 { sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L" sn\st "R" sn\st "R"] } \tuplet 6/4 { sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L" sn\st "R" sn\st "R"] } \tuplet 6/4 { sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L" sn->\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "R" sn->\st "L" sn\st "R" sn\st "L" sn\st "L"] } |

    }
    \break

    \textMark \markup \bold \small "EXERCISE 12"

    \repeat volta 2 {

      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn\st "L" sn\st "L"] } | \noBreak
      \tuplet 6/4 { sn16->[\st "R" sn\st "L" sn\st "R" sn\st "R" sn->\st "L" sn\st "R"] } \tuplet 6/4 { sn16[\st "L" sn\st "L" sn->\st "R" sn\st "L" sn\st "R" sn\st "R"] } \tuplet 6/4 { sn16->[\st "L" sn\st "R" sn\st "L" sn\st "L" sn->\st "R" sn\st "L"] } \tuplet 6/4 { sn16[\st "R" sn\st "R" sn->\st "L" sn\st "R" sn\st "L" sn\st "L"] } |

    }
    \break

}


\score {
  \new DrumStaff { \warmup }
  \layout { }
}


\score {
  \unfoldRepeats \new DrumStaff { \warmup }
  \midi { }
}
