const form = document.getElementById('form');
const errorBox = document.getElementById('error');
const submitButton = document.getElementById('submit');
const resultBox = document.getElementById('result');
const tilesBox = document.getElementById('tiles');
const cardsBox = document.getElementById('cards');
submitButton.disabled = false;

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function addRow(list, label, value) {
  if (!value) return;
  list.append(element('dt', '', label), element('dd', '', value));
}

function buildCard(result) {
  const detail = result.detail;
  const card = element('article', 'card');
  card.id = 'card-' + result.key;
  const heading = element('h2');
  heading.append(result.label + ' ', element('span', '', result.display));
  card.append(heading, element('p', 'summary', result.summary));
  if (detail.lookup === 0) {
    card.append(element('p', '', detail.note));
    return card;
  }
  const list = element('dl', 'rows');
  if (detail.value > 9) addRow(list, 'Tra bảng theo', 'Số rút gọn ' + detail.lookup);
  addRow(list, 'Đời', detail.life.name + ': ' + detail.life.branches);
  addRow(list, 'Hạng mục', detail.life.category);
  addRow(list, 'Tầng', detail.level);
  addRow(list, 'Hình và bóng', 'Số ' + detail.lookup + ' có bóng là số ' + detail.shadow + '.');
  addRow(list, 'Bước', detail.step);
  addRow(list, 'Đạo', detail.spirit.group + ' · ' + detail.spirit.position + ': ' + detail.spirit.meaning);
  card.append(list);
  return card;
}

function showResult(data) {
  tilesBox.replaceChildren();
  cardsBox.replaceChildren();
  data.results.forEach((result, index) => {
    const tile = element('button', 'tile');
    tile.type = 'button';
    tile.setAttribute('aria-pressed', index === 0 ? 'true' : 'false');
    const name = result.detail.life ? result.detail.life.name : 'Mệnh và Vận trùng nhau';
    tile.append(element('span', 'tile-label', result.label), element('span', 'tile-value', result.display), element('span', 'tile-name', name));
    tile.addEventListener('click', () => {
      tilesBox.querySelectorAll('.tile').forEach(other => other.setAttribute('aria-pressed', 'false'));
      tile.setAttribute('aria-pressed', 'true');
      document.getElementById('card-' + result.key).scrollIntoView({behavior: 'smooth', block: 'start'});
    });
    tilesBox.append(tile);
    cardsBox.append(buildCard(result));
  });
  resultBox.hidden = false;
  resultBox.scrollIntoView({behavior: 'smooth', block: 'start'});
}

form.addEventListener('submit', async event => {
  event.preventDefault();
  errorBox.textContent = '';
  const payload = {
    name: document.getElementById('name').value,
    day: document.getElementById('day').value,
    month: document.getElementById('month').value,
    year: document.getElementById('year').value,
    adult: document.getElementById('adult').checked,
  };
  submitButton.disabled = true;
  try {
    const response = await fetch('/calculate', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload)});
    const data = await response.json();
    if (!response.ok) { errorBox.textContent = data.error || 'Có lỗi, hãy thử lại.'; return; }
    showResult(data);
  } catch (error) {
    errorBox.textContent = 'Không kết nối được máy chủ. Hãy thử lại sau ít phút.';
  } finally {
    submitButton.disabled = false;
  }
});
