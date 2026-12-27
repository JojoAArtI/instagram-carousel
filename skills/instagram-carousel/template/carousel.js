// Adds the brand line, fits the big words, lights the photo below the text and reports layout problems.
// ?slide=2 shows one slide, ?sheet shows them all in a grid. scripts/render.py uses both.
(async () => {
  const query = new URLSearchParams(location.search)
  const slides = [...document.querySelectorAll('.slide')]
  const brand = document.querySelector('#brand')?.innerHTML ?? ''
  const problems = []

  for (const slide of slides)
    slide.insertAdjacentHTML('beforeend', `<div class="brand">${brand}</div>` + (slide.matches('.cover') ? '<div class="swipe">swipe →</div>' : ''))

  await Promise.all([...document.fonts].map(font => font.load().catch(() => problems.push(`font did not load: ${font.family}`))))
  if (document.readyState !== 'complete') await new Promise(done => addEventListener('load', done))
  for (const img of document.images) if (!img.naturalWidth) problems.push(`image did not load: ${img.getAttribute('src')}`)

  // One-line words shrink to fit the 912px text width. Their CSS size is the maximum.
  for (const el of document.querySelectorAll('.hero, .name, .big, .url')) {
    const scale = 912 / el.offsetWidth
    if (scale < 1) el.style.fontSize = parseFloat(getComputedStyle(el).fontSize) * scale + 'px'
  }

  slides.forEach((slide, i) => {
    const box = slide.getBoundingClientRect(), brandTop = slide.querySelector('.brand').getBoundingClientRect().top
    const content = [...slide.children].filter(el => !el.matches('.photo, .brand, .swipe'))
    const end = Math.max(0, ...content.map(el => el.getBoundingClientRect().bottom - box.top))
    slide.style.setProperty('--end', end + 'px')
    // A photo fills the space below the words, and so does the shape in the poster look.
    if (end < 800 && !slide.querySelector('.photo') && !getComputedStyle(slide).getPropertyValue('--shape'))
      problems.push(`slide ${i + 1} looks empty below the words. Add an example, a note, a bubble or a photo.`)
    for (const el of slide.querySelectorAll('h1, h1 span, h2, p, li, dt, dd, .note, .mail, .bubble, .code, .name, .url, .foot, .label, .top')) {
      const r = el.getBoundingClientRect(), text = el.textContent.trim().replace(/\s+/g, ' ').slice(0, 40)
      if (r.bottom > brandTop - 14) problems.push(`slide ${i + 1}: "${text}" runs into the brand line. Cut words.`)
      if (r.right > box.right - 40 || r.left < box.left + 40) problems.push(`slide ${i + 1}: "${text}" is too close to the side.`)
      if (parseFloat(getComputedStyle(el).fontSize) < 30) problems.push(`slide ${i + 1}: "${text}" is too small to read on a phone.`)
    }
  })
  if (slides.length > 20) problems.push(`${slides.length} slides. Instagram allows 20.`)

  if (query.has('slide')) slides.forEach((slide, i) => { slide.hidden = i + 1 !== +query.get('slide') })
  if (query.has('sheet')) document.body.classList.add('sheet')
  document.documentElement.dataset.report = JSON.stringify({ slides: slides.length, problems: [...new Set(problems)] })
})()
