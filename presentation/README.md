# Presentation

11 slides, about 8 to 9 minutes. All four members speak. Madiha Iram (S4) coordinates.

- [Editable PowerPoint](AAM_PRESENTATION.pptx), speaker notes in the notes pane
- [PDF copy](AAM_PRESENTATION.pdf)
- [Spoken script and who did what](SCRIPT.md)
- [Speaker notes per slide](SLIDES.md)
- [Rehearsal pack: run of show, script per speaker, viva questions](REHEARSAL.md)
- [Slide source](slides.json)

## Rebuild

From the repo root, with `python-pptx` and `Pillow` installed (`tools/submission_requirements.txt`):

```bash
python presentation/build_deck.py
soffice --headless --convert-to pdf --outdir presentation presentation/AAM_PRESENTATION.pptx
```

`build_deck.py` writes the PPTX and `SLIDES.md` from `slides.json`. Edit the JSON, not the PPTX.

Diagrams come straight from `diagrams/` and `planning/gantt.png`, so a redrawn diagram shows up on the next build. App screenshots come from `report/screens-new/` when the file exists, otherwise from the older copies in `assets/`.
