(() => {
  const by = id => document.getElementById(id);
  const query = by('findRecord'), platform = by('pickPlatform'), level = by('pickLevel');
  const cards = [...by('records').children];
  function filter() {
    const terms = query.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const card of cards) {
      const text = card.textContent;
      const matches = terms.every(term => text.toLowerCase().includes(term));
      card.hidden = !matches || !!(platform.value && card.dataset.platform !== platform.value)
        || !!(level.value && card.dataset.level !== level.value);
      if (!card.hidden) count++;
    }
    by('recordCount').textContent = count ? count+' of '+cards.length+' records' :
      'No matching records. Try fewer filters or contribute a measurement.';
  }
  query.oninput = platform.onchange = level.onchange = filter;
  by('clearFilters').onclick = () => {
    query.value = platform.value = level.value = '';
    filter();
    query.focus();
  };
  filter();
})();
