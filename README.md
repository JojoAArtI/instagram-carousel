<p align="center">
  <img src="media/banner.jpg" alt="Ask for a carousel. Get a carousel. Made by Joel." width="100%">
</p>

<h3 align="center">Say what it's about. Get finished Instagram slides, ready to upload.</h3>

<p align="center">
  Made by <a href="https://joelfrancis.me"><b>Joel Francis</b></a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-14110f" alt="MIT licence"></a>
  <a href="https://github.com/JojoAArtI/instagram-carousel/stargazers"><img src="https://img.shields.io/github/stars/JojoAArtI/instagram-carousel?color=ff4b1f" alt="GitHub stars"></a>
  <a href="https://www.skills.sh/jojoaarti/instagram-carousel"><img src="https://img.shields.io/badge/skills.sh-instagram--carousel-1c37f2" alt="On skills.sh"></a>
</p>

This is a skill for your AI agent. You ask for a carousel in plain words. It finds the angle, checks the facts, writes the slides, designs them, looks at the result, fixes what's off and gives you the images with a caption.

<p align="center">
  <img src="media/demo.gif" alt="Three prompts, each followed by the carousel it makes, swiping on a phone" width="800">
</p>

## Install

```bash
npx skills add JojoAArtI/instagram-carousel
```

Or paste this to Claude and let it do the work:

```text
Install the skill from https://github.com/JojoAArtI/instagram-carousel, then make me a carousel about [your topic].
```

<details>
<summary>Other ways to install</summary>

**Claude Code plugin**

```text
/plugin install instagram-carousel --marketplace JojoAArtI/instagram-carousel
```

**By hand:** copy `skills/instagram-carousel` into `~/.claude/skills/`.

</details>

You need Python 3 and Chrome, Chromium or Edge. There is nothing else to install and no API key.

## Ask for one

Copy any of these and change the words:

| You want | Say |
| --- | --- |
| A post from an idea | `Make a carousel about undoing mistakes in Git` |
| A post from something you wrote | `Turn this blog post into a carousel: [link or file]` |
| One like a post you saw | `I like this post, make one like it for my app: [link or screenshots]` |
| A list people save | `Make a carousel of 6 free design tools, with the catch for each` |
| Your colours | `Same thing, but in our brand colours. The logo is in /assets` |
| Ideas first | `Give me 3 carousel ideas for my bakery, then make the best one` |

In Claude Code you can also type `/instagram-carousel` and your topic.

## Four looks

It picks one to suit the subject, or you can name one.

### `gallery` for stories, careers and anything serious

> Turn my cold email guide into a carousel

<img src="media/gallery.webp" alt="Dark slides with old paintings behind large serif type" width="100%">

### `desktop` for code, tools and apps

> Make a carousel about undoing mistakes in Git

<img src="media/desktop.webp" alt="Slides that look like windows on an old computer, with Git commands" width="100%">

### `notebook` for advice, feelings and study notes

> Make one on how to say no, for people pleasers

<img src="media/notebook.webp" alt="Ruled paper slides with marker lettering, chat bubbles and a sticky note" width="100%">

### `poster` for launches and bold points

> Make a carousel about this skill

<img src="media/poster.webp" alt="Bright flat colour slides with very large type" width="100%">

All four of these carousels are in [`template/`](skills/instagram-carousel/template), so you can open them and see how they are made.

## What you get

- Slides at 1080 x 1350, numbered in the order you upload them
- One overview image, to see the whole post at once
- A caption with hashtags, and the source for every fact
- The slides as plain HTML, so you can change a word and export again

## Why the slides come out good

- **It checks before it writes.** It opens the source for each number, price and date. If there's a catch, the catch goes on the slide.
- **It keeps slides short.** One idea each, in words you'd use with a friend.
- **It looks at its own work.** A script flags text that runs off the slide, text too small for a phone, and missing pictures or fonts. Then the agent looks at every slide and fixes what a script can't see, like a covered face.
- **It never posts for you.** You get files. You decide.

## Make it yours

The colours sit at the top of each file in [`looks/`](skills/instagram-carousel/template/looks). Your name or logo goes in one place in the deck. To export by hand:

```bash
python skills/instagram-carousel/scripts/render.py path/to/deck.html
```

Use `python3` if your computer has no `python`.

Made a look of your own? Open a pull request. A look is one CSS file and one example deck.

## If you post one

Open an [issue](https://github.com/JojoAArtI/instagram-carousel/issues) with the link. I'd love to see it. And if this saved you an evening, a star helps other people find it.

## Licence and credits

[MIT](LICENSE), made by [Joel Francis](https://github.com/JojoAArtI). I also make [FounderHello](https://founderhello.in), which helps you email startup founders for internships and jobs.

- **Fonts:** Goudy Bookletter 1911, DM Sans, Bricolage Grotesque, Pixelify Sans, JetBrains Mono, Caveat Brush and Patrick Hand, all under the SIL Open Font License. Each licence is in [`template/fonts`](skills/instagram-carousel/template/fonts).
- **Paintings:** public domain, from the National Gallery of Art, Washington. They are listed in [`CREDITS.md`](skills/instagram-carousel/template/photos/CREDITS.md).

Not connected to Instagram or Meta.
