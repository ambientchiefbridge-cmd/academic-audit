// Progressively enhance the static site. Every row and link exists without scripts.
(() => {
  const menu = document.querySelector('.directory');
  for (const type of ['click', 'focusin']) {
    document.addEventListener(type, event => {
      if (menu.open && !menu.contains(event.target)) menu.open = false;
    });
  }
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.open) {
      menu.open = false;
      menu.querySelector('summary').focus();
    }
  });

  const sections = Array.from(document.querySelectorAll('.report-nav nav a'))
    .map(link => ({link, target: document.getElementById(link.hash.slice(1))}))
    .filter(item => item.target);
  if (sections.length) {
    let previous;
    function markSection() {
      const end = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
      const current = end ? sections.at(-1) :
        sections.filter(s => s.target.getBoundingClientRect().top <= 90).at(-1) || sections[0];
      if (previous === current) return;
      if (previous) previous.link.removeAttribute('aria-current');
      current.link.setAttribute('aria-current','location');
      previous = current;
    }
    window.addEventListener('scroll', markSection, {passive:true});
    markSection();
  }

  document.querySelectorAll('main input[placeholder], main textarea[placeholder], main select').forEach(control => {
    if (!control.labels.length && !control.hasAttribute('aria-label') && !control.hasAttribute('aria-labelledby')) {
      control.setAttribute('aria-label', control.placeholder || control.options[0]?.textContent || 'Filter');
    }
  });

  const selector = '.directory-table,#queue-table,#network-hubs-table,#roster-table,#articles-table';
  document.querySelectorAll(selector).forEach(table => {
    const heads = Array.from(table.tHead.rows[0].cells);
    const labels = heads.map(th => th.textContent);
    const body = table.tBodies[0];
    const rows = Array.from(body.rows);
    const panel = document.createElement('div');
    panel.className = 'table-window';
    table.before(panel);
    panel.append(table);
    table.classList.add('stackable');
    function describe(row) {
      if (row.cells.length !== heads.length || row.hasAttribute('data-labelled')) return;
      row.setAttribute('data-labelled','');
      Array.from(row.cells).forEach((cell, i) => cell.dataset.label = labels[i]);
    }
    if (!table.matches('.directory-table')) {
      rows.forEach(describe);
      return;
    }

    const tools = document.createElement('div');
    tools.className = 'directory-tools';
    tools.innerHTML = '<input type="search" aria-label="Search directory" placeholder="Search by name or identifier">' +
      '<select aria-label="Sort directory"><option value="">Default order</option></select>' +
      '<button class="clear-filters" type="button">Reset</button><span role="status"></span>';
    panel.before(tools);
    const query = tools.querySelector('input');
    const sort = tools.querySelector('select');
    const count = tools.querySelector('span');
    const more = document.createElement('button');
    more.type = 'button';
    more.className = 'btn more-rows';
    panel.after(more);
    const batch = 50;
    let limit = batch;
    const data = rows.map(row => ({row, search: row.textContent.toLowerCase()}));
    const collator = new Intl.Collator('en', {numeric:true,sensitivity:'base'});
    function value(row, column) {
      const raw = row.cells[column].textContent.trim();
      if (!raw) return null;
      return column < 2 || column === 9 ? raw : parseFloat(raw.replace(/^\[/,''));
    }
    function refresh() {
      const term = query.value.toLowerCase().trim();
      const found = data.filter(item => item.search.includes(term));
      heads.forEach(th => th.removeAttribute('aria-sort'));
      if (sort.value) {
        const column = Number(sort.value.slice(1));
        const sign = sort.value[0] === '+' ? 1 : -1;
        heads[column].setAttribute('aria-sort', sign === 1 ? 'ascending' : 'descending');
        found.sort((a,b) => {
          const x = value(a.row,column), y = value(b.row,column);
          if (x === null || y === null) return Number(x === null) - Number(y === null);
          return sign * (typeof x === 'number' ? x-y : collator.compare(x,y));
        });
      }
      const visible = found.slice(0,limit).map(item => item.row);
      visible.forEach(describe);
      body.replaceChildren(...visible);
      panel.hidden = !found.length;
      count.textContent = found.length ? visible.length + ' of ' + found.length.toLocaleString() + ' records' : 'No matching records';
      more.hidden = limit >= found.length;
      more.textContent = 'Show ' + Math.min(batch,found.length-limit) + ' more';
    }
    function resetLimit() { limit = batch; refresh(); }
    heads.forEach((th,i) => {
      for (const direction of ['+','-']) {
        sort.add(new Option(labels[i] + (direction === '+' ? ' ↑' : ' ↓'), direction + i));
      }
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = labels[i];
      button.addEventListener('click', () => {
        sort.value = sort.value === '+' + i ? '-' + i : sort.value === '-' + i ? '+' + i :
          (i < 2 || i === 9 ? '+' : '-') + i;
        resetLimit();
      });
      th.replaceChildren(button);
    });
    more.addEventListener('click', () => { limit += batch; refresh(); });
    tools.querySelector('button').addEventListener('click', () => {
      sort.value = query.value = '';
      resetLimit();
      query.focus();
    });
    query.addEventListener('input', resetLimit);
    sort.addEventListener('change', resetLimit);
    resetLimit();
  });
})();
