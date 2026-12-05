// Mã của trang thiết kế giải pháp: hiện chín câu chọn nhanh, gửi mô tả để nhận ba giải pháp, gửi thông tin liên hệ khi khách đồng ý.
const form = document.getElementById('form');
const textBox = document.getElementById('text');
const choicesBox = document.getElementById('choices');
const submitButton = document.getElementById('submit');
const errorBox = document.getElementById('error');
const noticeBox = document.getElementById('notice');
const resultsBox = document.getElementById('results');
const contactBox = document.getElementById('contact');
const leadForm = document.getElementById('lead-form');
const leadError = document.getElementById('lead-error');
const leadButton = document.getElementById('lead-submit');
let lastSolutions = [];

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

async function postJson(path, data) {
  const response = await fetch(path, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)});
  const body = await response.json().catch(() => ({error: 'Có lỗi. Hãy thử lại sau.'}));
  if (!response.ok) throw new Error(body.error || 'Có lỗi. Hãy thử lại sau.');
  return body;
}

function selectedChoices() {
  return [...choicesBox.querySelectorAll('input:checked')].map((input) => Number(input.value));
}

function buildCard(result, index) {
  const card = element('article', index === 0 ? 'card first' : 'card');
  card.append(element('p', 'priority', result.priority));
  card.append(element('h2', '', 'Giải pháp ' + result.name));
  card.append(element('p', 'plain-name', result.market_name));
  card.append(element('p', 'label', 'Vì sao'), element('p', '', result.reason));
  card.append(element('p', 'label', 'Bạn nhận được'), element('p', '', result.benefit));
  card.append(element('p', 'label', 'Làm trong 7 ngày'));
  const list = element('ol');
  result.seven_days.forEach((step) => list.append(element('li', '', step)));
  card.append(list);
  return card;
}

function showNeedMore(data) {
  resultsBox.hidden = true;
  contactBox.hidden = true;
  noticeBox.textContent = data.message;
  noticeBox.hidden = false;
  choicesBox.scrollIntoView({behavior: 'smooth', block: 'start'});
}

function showResults(data) {
  noticeBox.hidden = true;
  resultsBox.replaceChildren(...data.results.map(buildCard));
  resultsBox.hidden = false;
  contactBox.hidden = false;
  lastSolutions = data.results.map((result) => result.number);
  resultsBox.scrollIntoView({behavior: 'smooth', block: 'start'});
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  errorBox.textContent = '';
  submitButton.disabled = true;
  try {
    const data = await postJson('/recommend', {text: textBox.value, choices: selectedChoices()});
    if (data.status === 'need_more') showNeedMore(data); else showResults(data);
  } catch (error) {
    errorBox.textContent = error.message;
  } finally {
    submitButton.disabled = false;
  }
});

leadForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  leadError.textContent = '';
  leadButton.disabled = true;
  try {
    await postJson('/lead', {
      name: document.getElementById('name').value,
      contact: document.getElementById('contact-info').value,
      need: [textBox.value, document.getElementById('need').value].filter(Boolean).join(' | ').slice(0, 1500),
      solutions: lastSolutions,
      consent: document.getElementById('consent').checked,
    });
    leadForm.replaceWith(element('p', 'saved', 'Đã nhận thông tin. Chúng tôi sẽ liên hệ bạn sớm.'));
  } catch (error) {
    leadError.textContent = error.message;
    leadButton.disabled = false;
  }
});

fetch('/questions').then((response) => response.json()).then((list) => {
  list.forEach((item) => {
    const label = element('label', 'choice');
    const input = element('input');
    input.type = 'checkbox';
    input.value = item.number;
    label.append(input, element('span', '', item.question));
    choicesBox.append(label);
  });
  submitButton.disabled = false;
}).catch(() => { errorBox.textContent = 'Không tải được câu hỏi. Hãy tải lại trang.'; });
