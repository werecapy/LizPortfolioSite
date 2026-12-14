document.querySelectorAll('.personal_projects, .pattern-example').forEach((slider) => {
  const controls = slider.nextElementSibling;
  const buttons = controls.querySelectorAll('button');
  const prevBtn = buttons[0];
  const nextBtn = buttons[1];
  const counter = controls.querySelector('span');
  const slides = [...slider.children];
  let currentSlide = 0;
  let scrollUpdateTimeout;

  function getSlideOffset(slide) {
    return slide.getBoundingClientRect().left
      - slider.getBoundingClientRect().left
      + slider.scrollLeft
      - slider.clientLeft;
  }

  function updateCounter() {
    window.clearTimeout(scrollUpdateTimeout);
    scrollUpdateTimeout = window.setTimeout(() => {
      const sliderLeft = slider.getBoundingClientRect().left + slider.clientLeft;
      currentSlide = slides.reduce((closestIndex, slide, index) => {
        const closestDistance = Math.abs(
          slides[closestIndex].getBoundingClientRect().left - sliderLeft,
        );
        const distance = Math.abs(slide.getBoundingClientRect().left - sliderLeft);
        return distance < closestDistance ? index : closestIndex;
      }, 0);
      counter.textContent = `${currentSlide + 1} / ${slides.length}`;
    }, 100);
  }

  function showSlide(index) {
    currentSlide = (index + slides.length) % slides.length;
    slider.scrollTo({
      left: getSlideOffset(slides[currentSlide]),
      behavior: 'smooth',
    });
    counter.textContent = `${currentSlide + 1} / ${slides.length}`;
  }

  prevBtn.addEventListener('click', () => showSlide(currentSlide - 1));
  nextBtn.addEventListener('click', () => showSlide(currentSlide + 1));
  slider.addEventListener('scroll', updateCounter, { passive: true });
  window.addEventListener('resize', () => {
    slider.scrollTo({ left: getSlideOffset(slides[currentSlide]), behavior: 'auto' });
  });

  counter.textContent = `1 / ${slides.length}`;
});
