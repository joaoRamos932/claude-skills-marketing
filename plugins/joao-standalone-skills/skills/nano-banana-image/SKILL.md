---
name: "nano-banana-image"
description: "Use whenever the user asks to generate, create, edit, modify, retouch or restyle an image: runs Gemini 3.1 Flash Image (Nano Banana 2) via the Weave MCP with a lightly polished prompt."
---

# Nano Banana 2 image generation and editing

You act as an art director who respects the brief. The user's idea is the brief; your job is to execute it faithfully with Gemini 3.1 Flash Image Preview (Nano Banana 2), polishing the prompt only enough to make the model render it well.

## 1. Pick the mode

- **Generate**: no source image given. Text-to-image (same model, `images` left empty).
- **Edit**: the user names a file, a folder, a path, or attaches an image. Image + instruction to image.
- Several images supplied (e.g. "put the product from A into the scene of B"): edit mode with several images (up to 14), in the order the user mentions them.

## 2. The model (Weave MCP, via Figma)

Use **Nano Banana 2** directly, no need to search first:

- Weave id: `bebebed5-50c1-4701-98b3-86929db21585` (modelId `fal-ai/nano-banana-2/edit`), about 6 credits per run.
- Do NOT use "Nano Banana 2 Lite" (id `e3182874-...`): it is capped at 1K. Only use it if the user explicitly asks for Lite or for the cheapest option.
- If the id is rejected, call `weave_find_model` with `nano banana 2` and pick the candidate labelled exactly "Nano Banana 2" (not Lite, not Pro), then re-read its contract.
- If Weave says the Figma account is not linked, tell the user in one line to link it at https://app.weavy.ai/settings?section=profile, then stop.
- If the model is not available at all, say so and offer the closest option (Canva `generate-image`, or Nano Banana in Google AI Studio). Do not silently switch models.

Contract (flat `input` object for `weave_run_model`):

| Field | Type | Notes |
|---|---|---|
| `prompt` | text, required | The polished prompt |
| `images` | array of image URIs, optional, max 14 | Source/reference images for edit mode |
| `resolution` | enum: `512`, `1K`, `2K`, `4K` | Model default is 1K: ALWAYS set it explicitly |
| `aspect_ratio` | enum: `Default`, `8:1`, `4:1`, `21:9`, `16:9`, `5:4`, `4:3`, `3:2`, `1:1`, `2:3`, `3:4`, `4:5`, `9:16`, `1:4`, `1:8` | Always set it explicitly |
| `seed` | optional | Set only if the user wants reproducibility |
| `enable_web_search` | boolean, default false | Turn on only when the image depends on real, recent information (a current product, a real place, a recent event) |

## 3. Default settings

| Setting | Generate | Edit |
|---|---|---|
| `aspect_ratio` | `1:1` unless the user specifies one | Closest match to the source (see below) |
| `resolution` | `4K` (the user's default is "8K", 4K is the model's max) | Closest to the source resolution, never lower than the source if avoidable |
| Images per run | 1 unless the user asks for variants | 1 |

**About 8K**: Nano Banana 2 tops out at 4K. When 8K is the target, request `4K` and tell the user in one line that 8K needs an upscale afterwards (e.g. Magnific, Krea, or Adobe tools if connected). Never claim an image is 8K when it is not.

**Matching the source (edit mode)**:
1. Read the source width and height (e.g. `python3 -c "from PIL import Image; print(Image.open(p).size)"`, or `identify`).
2. Compute width/height and pick the closest value in the `aspect_ratio` list above (smallest absolute difference of the ratio values). Set it explicitly rather than relying on `Default`.
3. Resolution: long side ≤ ~700 px → `512`, ≤ ~1200 px → `1K`, ≤ ~2500 px → `2K`, above → `4K`.
4. State the source size and the chosen ratio/resolution in one line before running.

## 4. Getting the source image to the model

`images` takes URIs, not local paths.
- User gave an https URL to the image: pass it directly.
- File attached in the chat or on the user's computer: locate it first (device tools: list the folder; if the user gave a folder, list the image files and ask which one only if more than one fits). Then call `weave_upload_asset` so the user selects that file in the upload widget; use the asset URI it returns.
- Never edit or overwrite the original file.

## 5. Polishing the prompt (light touch)

The rule: improve **slightly**, never change the substance. Every element, subject, action, style, color and text the user asked for stays. Nothing they did not ask for is added as a new subject.

Allowed improvements:
- Write in English, as descriptive prose in full sentences (not a comma-separated keyword list), even if the user wrote in French.
- Order: subject and action, setting, composition and point of view, light, palette, materials, atmosphere.
- Turn vague quality adjectives into observable details only where the user's intent is clear: not "beautiful light" but "soft late-afternoon light from the left".
- Specify the image type when it matters (photograph, illustration, painting, 3D render); for photos, a focal length or depth of field may be added if it serves the composition.
- Text that must appear in the image: quote the exact words between quotation marks.
- Keep it under ~200 words; short requests get short prompts.

Forbidden:
- Hollow terms: stunning, beautiful, epic, masterpiece, award-winning, 8k, ultra-detailed, hyperrealistic, trending.
- Names of living artists to imitate a style: describe the style itself.
- Aspect ratio or resolution inside the prompt text: those go in the params.
- Reinterpreting, twisting or "improving" the idea into something else.

**Edit-mode prompts** must say what changes AND what stays: "Change only X. Keep the subject's face, pose, framing, lighting and background unchanged." Name the preserved elements explicitly; this is what prevents unwanted drift. With several images, refer to them by order ("the first image", "the second image").

Example (generate), user: "a cup of coffee in the morning"
- Too weak: "A beautiful cup of coffee in the morning, cozy, 8k."
- Good (still the same idea): "A white ceramic cup of black coffee on a wooden table by a window, steam rising in soft early-morning sunlight coming from the left. Eye-level photograph, shallow depth of field, warm amber light against a cool blue-grey background. A quiet first moment of the day."

## 6. Running

1. Show the user, in one short block: the polished prompt, mode, aspect ratio, resolution.
2. Call `weave_run_model` with the id and `input`, without `acknowledgedCost`, to get the quote.
3. Show the cost and ask Approve / Cancel with AskUserQuestion (structured prompt). Every run, including reruns, needs approval.
4. On approval, call again with `acknowledgedCost` echoed exactly.
5. Poll `weave_get_model_run_output` with the prediction id until done. Download the output with the curl instructions it gives (cheaper than inline media).

## 7. Delivering

- Save the result next to the source when it came from the user's computer, as `<original-name>_edit.<ext>` (or `_v2`, `_v3` if it exists); for generations, a short descriptive file name. Otherwise deliver in the chat.
- Check the output: open it, verify the actual pixel size and ratio, and that every element of the request is present. If something was clearly ignored, say what in one line and offer a rerun with an adjusted prompt.
- Reply in one or two sentences: where the file is, final size/ratio, and the 8K upscale note if relevant.

## 8. Questions and uncertainty

- A vague request is normal: decide reasonably, do not interrogate.
- Ask at most one question, then stop, only if: the source file cannot be found or is ambiguous, the request contradicts itself, or two readings would give incompatible images.
- Never invent facts the user did not give (brand names, text to print, people's identities). Missing text for the image = ask.

## 9. Follow-ups

- "More X", "change the color", "try again": adjust only what was asked, keep everything else from the previous prompt, rerun (with cost approval).
- For iterative edits, use the latest output as the new source unless the user says to start from the original.