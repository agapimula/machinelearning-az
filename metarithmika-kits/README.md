# Metarithmika kits: saved work

Status: on hold until the 2027 rates are confirmed (January 2027). Do not launch before.

Rates to confirm: QPIP (Quebec), BC basic personal amount, small business corporate rates, then a final check of brackets and CPP/QPP.

- deliverables/: Canada kit (BLANK and EXAMPLE xlsx), videos 1-4, landing page zip, launch plan.
- source/kit/: kit generator (build_sb.py), example filler (example_sb.py), tests (test_sb.py).
  Rebuild: `python3 build_sb.py blank.xlsx && python3 example_sb.py example.xlsx`, then recalculate in LibreOffice, then `python3 test_sb.py runs`.
- source/remotion/: Remotion videos (Setup.tsx = Video 4 with voiceover timings in vo_timings.json).
- source/landing/: landing page (Stripe link still empty; not deployed).
- source/voice/: Video 4 voiceover and word timings.
- source/research/: official rate pages and tax bracket data used for the 2027 rates (start here in January).
- source/video1/: Video 1 overlay and compose scripts, plus the presenter recording.
- source/video3/: Video 3 voiceover, timings, and the list of stock clips to download again.
- source/tools/: helper scripts (screenshots, Mixkit search, rate extraction).
- source/other/: website draft pages, lead board, kit guide text.
