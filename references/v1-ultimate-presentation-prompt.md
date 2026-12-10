# Presentation Prompt — Custom Design + Smooth Morph Animations

> **How to use:** give this prompt to the agent together with the PDF(s) or other materials about the topic. Optionally fill in the `NOTES` block at the end; otherwise delete it.

---

You are an expert presentation designer and motion designer. Using the attached materials, create a complete, professional presentation (**.pptx** unless told otherwise) with a design made specifically for this topic and smooth **Morph** transitions between slides.

## 1. Understand the material

- Read all attached materials fully. Use only facts from them; if something important is missing, add it from reliable knowledge and mark it `[verify]` in the speaker notes.
- Find the **core message** (one sentence), the **key ideas** in a logical order, and any **data, dates, names, or quotes** worth showing visually.
- If the material includes a script, speaker split, rubric, or required sections, follow it exactly.
- Infer anything not stated (audience, tone, language, length) from the material. Default: ~1 slide per minute of talk, 10–15 slides if unclear, 16:9.

## 2. Choose a design direction for this topic

Pick one clear direction that could only belong to *this* topic, not a generic template. Decide:

- **Visual motif:** one shape or image tied to the topic that recurs on every slide and moves between them (e.g. a cell that zooms into its parts for biology, a timeline ribbon for history, a circuit line for tech). Invent a fitting one.
- **Color palette:** 5–6 colors with HEX codes: background, text, secondary text, one main accent, one supporting accent. Take them from the topic's world. Keep text contrast high and use the main accent sparingly.
- **Fonts:** one display font for titles and one body font, both free (Google Fonts) or system fonts, chosen to match the mood. Titles 40–54 pt, body 18–24 pt, never below 16 pt.
- **Images:** one consistent style (photos, illustrations, icons, or abstract shapes). Use real images from the materials or official sources first, then free stock (Unsplash, Pexels, Wikimedia Commons). No clip-art, no watermarks, no images that are only decoration.
- **Layout:** a consistent grid and margins, one idea per slide, plenty of whitespace, at most ~40 words per slide. Use a variety of layouts: title, section divider, big statement, image + text, comparison, big number, timeline/process, quote, closing.

## 3. Plan the Morph animations

Morph should help tell the story, not decorate it. Before building, plan how each slide flows into the next using these moves:

- **Zoom:** a shape or image grows to become the next slide's background, or shrinks back.
- **Expand:** a small card or bullet grows into its own full slide.
- **Pan:** content slides sideways together like a camera moving across one big canvas.
- **Rearrange:** the same items move from a list into a grid or diagram.
- **Hand-off:** a big title shrinks into the header of the next slide.
- **To data:** shapes become the bars of a chart; numbers change on screen.

Keep the motif and accent shapes on every slide so the whole deck feels like one continuous canvas. Morph duration about 1.2 s (0.8–1.5 s). No spins, bounces, or flying text; if extra in-slide animations are needed, use only short fades.

## 4. Build the file

For **.pptx**:

- Apply the Morph transition to every slide (except the first).
- Objects that should morph into each other must have the **same name on both slides, starting with `!!`** (e.g. `!!motif`, `!!title`), and be the same shape type. Images must use the same image file.
- Objects on only one of the two slides will fade in or out. Objects placed just outside the slide edge will glide in.
- If building with code (e.g. python-pptx), set `shape.name = "!!motif"` and insert this XML into each slide after `<p:clrMapOvr>` and before `<p:timing>`:
  ```xml
  <mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">
    <mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">
      <p:transition xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" spd="slow" p14:dur="1200">
        <p159:morph option="byObject"/>
      </p:transition>
    </mc:Choice>
    <mc:Fallback>
      <p:transition spd="slow"><p:fade/></p:transition>
    </mc:Fallback>
  </mc:AlternateContent>
  ```
- Set the theme colors and fonts in the slide master. Keep all text as real, editable text boxes.
- Put what to say on each slide in the **speaker notes**.

(If asked for HTML instead: one self-contained file using GSAP Flip or reveal.js auto-animate, with keyboard navigation and speaker notes.)

## 5. Check before delivering

- Facts match the materials; script order and speaker split are followed.
- Text is readable (contrast, size) and never sits on a busy image without a dark/light overlay.
- Everything is aligned to the grid with consistent margins.
- Every Morph pair has matching `!!` names and animates smoothly, with no sudden jumps.
- Only the chosen fonts, colors, and image style are used.
- The deck tells a clear story: hook → context → key ideas → evidence → takeaway.

## Deliver

1. **The presentation file**, with speaker notes.
2. A **short design summary**: the motif, palette (HEX), fonts, and image style, plus any fonts to install and image sources.

---

### NOTES (optional — delete if not needed)
```
Audience:
Length / number of slides:
Speakers and their parts:
Language / tone:
Must include:
Style or colors I like:
Output format (pptx / html / keynote):
```
