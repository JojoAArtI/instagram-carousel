---
name: instagram-carousel
description: Make Instagram carousel posts as ready-to-upload 1080x1350 images, with captions. Covers the idea, fact-checking, slide copy, design and export. Use this whenever the user wants an Instagram carousel, swipe post, slideshow post or "slides for insta", shares an Instagram post and wants ones like it, or wants to turn a blog post, list, guide or product into social slides, even if they never say "carousel". Also fits LinkedIn image carousels.
---

# Instagram carousel

Make a carousel people stop on, swipe through and save. You write the slides as plain HTML in one of four ready-made looks, and a script exports them as images.

Needs Python 3 and Chrome, Chromium or Edge. Nothing else to install.

People come here to skip the work, so keep it moving. If they gave a topic, make sensible choices, build the whole thing, then show it. Ask a question only when you cannot guess the answer and a wrong guess would waste the result.

## 1. Learn what you need

You need a name or brand for the bottom of each slide, who the post is for, and what the reader should do at the end. Look in the project and the conversation first. With no brand at all, use the person's name or handle, and end on "Save this" and a question.

If the user shares a post they like, look at every slide, not only the cover. Note how the cover hooks, how much is on each slide, how the type is mixed and what the last slide asks for. Borrow that structure. Write your own words and use your own pictures, because copying theirs is taking someone's work and followers notice.

## 2. Pick an idea worth saving

People save things they will need again. Three shapes do that well:

| Shape | Example | Slides in the middle |
| --- | --- | --- |
| List | 6 internships outside the US | One item each |
| Steps | How to land an internship | One step each, numbered |
| Steal this | A cold email to a founder | The whole thing first, then each part explained |

Look for the detail other posts leave out. In a list of internships, the useful part was the catch: one job ran 9am to 9pm, six days a week. An honest downside makes the rest believable.

If the user did not name a topic, suggest three titles and recommend one.

## 3. Check the facts

A carousel gets screenshotted and passed around without its caption, so a wrong fact cannot be fixed later.

- Open the original source for every number, price, date and name. A search result or a list that repeats it is not enough.
- Look for conditions that would waste the reader's time: country, visa, language, age, closing date.
- If something can go out of date, put the date you checked it on the last slide.
- Never invent users, results, quotes or reviews. Label made-up examples as made up.
- Name other companies only to say something true about them. Do not suggest they endorse the brand.

Keep the list of sources. It goes in the captions file, so the user can check again on the day they post.

## 4. Write the slides

Use 6 to 10 slides: a cover, one idea per slide, and a last slide with one thing to do.

**Cover.** One line, broken into three sizes. The biggest word is the thing the reader wants: "How to land an / **Internship** / at a startup". Add a short line at the bottom that gives a reason to swipe.

**Middle.** A heading of about 3 to 8 words, then no more than about 35 words. Use the bright colour for the one line to remember. Show a bad and a good version where you can, because examples teach faster than advice.

**Last slide.** Say what the brand does in one plain sentence, give the website in large type, then "Link in bio". Links in captions cannot be tapped.

Write the way the user talks. Short, plain sentences, no hype, no filler. Say each slide out loud and cut what you would not say to a friend.

## 5. Build the deck

Pick the look that suits the subject. Each has an example deck.

| Look | Suits | Start from |
| --- | --- | --- |
| gallery | Stories, careers, money, anything serious. Dark photos, serif type | `cold-email.html` |
| poster | Launches, opinions, short bold points. Flat colour, huge type, no photos needed | `ask-for-one.html` |
| desktop | Code, tools, apps. An old computer with windows | `undo-git.html` |
| notebook | Advice, feelings, study notes. Ruled paper, marker, chat bubbles | `say-no.html` |

Copy everything in this skill's `template/` folder into a new folder in the user's project. Copy it, rather than linking to the skill's folder, so the deck still works when it is moved or shared. Keep the example nearest your idea, rename it to suit the post and rewrite its slides. Remove the other examples and the photos you do not use. Several decks can share one folder.

Read the example before you write, because it shows the blocks in use. Then replace what belongs to it: the name or logo inside `<template id="brand">`, and the last slide.

To match a brand, change the colour variables at the top of the look's file in `looks/`, or of `carousel.css` for gallery. Keep to one bright colour in gallery, desktop and notebook. The fonts cover Latin alphabets. For Hindi, Arabic, Chinese and others, add a font that has the script.

A few things to know:

- **notebook** and **desktop** have plain backgrounds, so a heading and one line leave the slide half empty. Give every slide something to look at: a bubble, a note, some code, a list or a photo.
- **notebook** shows a photo as a small taped-in snapshot at the bottom right. Keep the words on that slide above it.
- **poster** prints a photo in the slide's colour, so pick one with strong light and dark.
- **desktop** has a pixel font whose capital B looks like a G. Word headings to avoid it. Window titles come from `data-title`, or from `<small>` in a note.

### Blocks

| Block | Use |
| --- | --- |
| `<section class="slide cover">` | Cover. Inside `h1`: spans `before`, `hero`, `after`. Then `<p class="foot">`. "Swipe" is added for you |
| `<section class="slide">` | Any other slide. The brand line is added for you |
| `<section class="slide end">` | Last slide, with `<p class="url">` for the website |
| `<img class="photo">` | Background, first in the slide. Darkened behind the words automatically |
| `<div class="stamp">1</div>` | Step number, before the `h2` |
| `<div class="stack">` | Wraps everything under a heading and spaces it evenly |
| `<p class="pop">` | The line to remember |
| `<li class="no">`, `<li class="yes">` | Bad and good examples. Plain `li` gives a dot |
| `<div class="note"><small>Title</small>Text</div>` | Strip of paper for a warning, a catch or an example |
| `<div class="mail">` | An email or message, with `<p class="subject">`. Highlight with `<mark>` |
| `<div class="bubble">` | A text message, a prompt or a quote. In notebook, add `in` for one you received |
| `<div class="code">` | A command or a few lines of code. Break lines with `<br>` |
| `<p class="label" style="right:56px;top:985px">` | Small tilted tag on a cover photo |
| `<p class="fine">` | Small print |

One company, tool or book per slide:

```html
<section class="slide">
  <img class="photo" src="photos/may-night.webp">
  <div class="top"><img src="logos/acme.png">Manchester, UK</div>
  <span class="name">Acme</span>
  <p>What they make, in one plain sentence.</p>
  <div class="stack">
    <dl>
      <div><dt>Role</dt><dd>Summer intern</dd></div>
      <div><dt>Pay</dt><dd class="big">£3,500 a month</dd></div>
    </dl>
    <div class="note"><small>The catch</small>What they should know first.</div>
  </div>
</section>
```

### Pictures

- Use the user's own photos if they have some. A face on the cover is good at stopping the scroll.
- Otherwise use pictures that are free to reuse, such as public-domain paintings from the National Gallery of Art or The Met. Check the licence of each one and note where it came from.
- In gallery, give each slide a different picture or crop. Move a crop with `style="object-position:50% 20%"`.
- On a gallery cover, the words fill the top 500px. Set `style="--photo-top:330px"` on the section so the face lands below them. For a wide picture, also set `--photo-width` and `--photo-left`.

## 6. Export and look

```bash
python <this skill>/scripts/render.py path/to/deck.html
```

Use `python3` if there is no `python`.

This writes `1.png`, `2.png` and so on, plus `overview.png`, into a folder named after the deck. It lists text that runs off the slide, text too small for a phone, slides that look empty, and missing pictures or fonts. Shorten the words before you shrink the type. Fill an empty slide with something useful, such as an example or the catch, not padding.

The script cannot judge looks, so open `overview.png`, then the cover at full size, and check:

- Is the cover clear in one second, at thumbnail size?
- Is a face hidden behind words, or cut off?
- Can every line be read easily against its picture?
- Does a line end with one lonely word? Reword it.
- Does any slide look empty or crammed next to the others?

Fix what you find and export again. Two or three rounds is normal.

## 7. Write the captions

Save a `captions.md` beside the decks. For each post give:

- The caption: a first line that works on its own, two or three short lines, one question worth answering, "link in bio", and up to five hashtags.
- The sources, with the date you checked them.
- Anything to do before posting, such as putting the link in the bio or checking that a listing is still open.

Only suggest "comment WORD and I'll send you…" if the user will really reply to each person.

## 8. Hand over

Show the overview image, link the folder and say which post to put up first and why. The user uploads the slides in order. Do not post for them unless they ask.
