// Mã của trang thiết kế giải pháp: hiện chín câu chọn nhanh, gửi mô tả để nhận ba giải pháp, gửi thông tin liên hệ khi khách đồng ý.
// Mọi chữ được gán bằng textContent, không chèn mã HTML từ dữ liệu.
const form = document.getElementById('form');
const textBox = document.getElementById('text');
const choicesBox = document.getElementById('choices');
const submitButton = document.getElementById('submit');
const errorBox = document.getElementById('error');
const noticeBox = document.getElementById('notice');
const resultsArea = document.getElementById('results-area');
const resultsBox = document.getElementById('results');
const contactBox = document.getElementById('contact');
const leadForm = document.getElementById('lead-form');
const leadError = document.getElementById('lead-error');
const leadButton = document.getElementById('lead-submit');
const selectedCount = document.getElementById('selected-count');
// Trang đặt data-fold-later="true" trên thẻ body thì giải pháp ưu tiên hai và ba thu gọn, khách bấm để mở.
const foldLater = document.body.dataset.foldLater === 'true';
let lastSolutions = [];
// Mô tả đã dùng để ra ba giải pháp: biểu mẫu tư vấn gửi đúng mô tả này, kể cả khi khách sửa ô mô tả sau đó.
let lastProblem = '';
// Dấu của đầu vào (mô tả và tình huống) đã tạo ra ba giải pháp đang hiển thị.
let resultInputKey = '';
// Đang gửi yêu cầu tư vấn thì nút luôn khoá, tránh gửi trùng hai lần.
let leadSending = false;

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

async function postJson(path, data) {
  const response = await fetch(path, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)});
  const body = await response.json().catch(() => ({error: 'Hệ thống đang gặp lỗi. Vui lòng thử lại sau.'}));
  if (!response.ok) throw new Error(body.error || 'Hệ thống đang gặp lỗi. Vui lòng thử lại sau.');
  return body;
}

function selectedChoices() {
  return [...choicesBox.querySelectorAll('input:checked')].map((input) => Number(input.value));
}

function updateSelectedCount() {
  if (!selectedCount) return;
  const count = selectedChoices().length;
  selectedCount.textContent = count ? `Đã chọn ${count} tình huống` : '';
}

function buildBlock(label, content) {
  const block = element('div', 'block');
  block.append(element('p', 'label', label));
  block.append(content);
  return block;
}

function buildCard(result, index) {
  const card = element('article', index === 0 ? 'card first' : 'card');
  card.dataset.rank = String(index + 1);
  const head = element('div', 'card-head');
  head.append(element('span', 'rank', String(index + 1)));
  const titles = element('div', 'titles');
  const meta = element('div', 'meta');
  meta.append(element('p', 'priority', result.priority));
  meta.append(element('span', 'category-tag', result.category));
  titles.append(meta);
  titles.append(element('h3', 'title', 'Giải pháp ' + result.name));
  titles.append(element('p', 'plain-name', result.market_name));
  head.append(titles);
  const body = element('div', 'card-body');
  body.append(buildBlock('Căn cứ đề xuất', element('p', 'reason', result.reason)));
  body.append(buildBlock('Kết quả bạn nhận được', element('p', 'benefit', result.benefit)));
  const list = element('ol', 'steps');
  result.seven_days.forEach((step) => list.append(element('li', '', step)));
  body.append(buildBlock('Kế hoạch 7 ngày', list));
  if (foldLater && index > 0) {
    const details = element('details', 'fold');
    const summary = element('summary');
    summary.append(head);
    details.append(summary, body);
    card.append(details);
  } else {
    card.append(head, body);
  }
  return card;
}

function showNeedMore(data) {
  resultsArea.hidden = true;
  contactBox.hidden = true;
  // Vùng thông báo luôn có trong cây trợ năng, chỉ đổi nội dung, để trình đọc màn hình đọc được.
  noticeBox.textContent = data.message;
  noticeBox.scrollIntoView({behavior: 'smooth', block: 'center'});
}

function showResults(data, requestText, requestKey) {
  noticeBox.textContent = '';
  resultsBox.replaceChildren(...data.results.map(buildCard));
  resultsArea.hidden = false;
  contactBox.hidden = false;
  lastSolutions = data.results.map((result) => result.number);
  lastProblem = requestText;
  resultInputKey = requestKey;
  leadError.textContent = '';
  refreshLeadState();
  document.body.classList.add('has-results');
  resultsArea.scrollIntoView({behavior: 'smooth', block: 'start'});
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  errorBox.textContent = '';
  submitButton.disabled = true;
  try {
    const requestText = textBox.value;
    const requestKey = currentInputKey();
    const data = await postJson('/recommend', {text: requestText, choices: selectedChoices()});
    if (data.status === 'need_more') showNeedMore(data); else showResults(data, requestText, requestKey);
  } catch (error) {
    errorBox.textContent = error.message;
  } finally {
    submitButton.disabled = false;
  }
});

leadForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  if (leadSending) return;
  if (inputIsStale()) { refreshLeadState(); return; }
  leadSending = true;
  leadError.textContent = '';
  leadButton.disabled = true;
  try {
    await postJson('/lead', {
      name: document.getElementById('name').value,
      contact: document.getElementById('contact-info').value,
      problem: lastProblem,
      need: document.getElementById('need').value,
      solutions: lastSolutions,
      consent: document.getElementById('consent').checked,
    });
    leadForm.replaceWith(element('p', 'saved', 'Chúng tôi đã nhận thông tin bạn gửi và sẽ liên hệ với bạn trong thời gian sớm nhất.'));
  } catch (error) {
    leadSending = false;
    leadError.textContent = error.message;
    leadButton.disabled = false;
    refreshLeadState();
  }
});

// Khách sửa mô tả hoặc đổi tình huống sau khi đã có kết quả thì khoá nút gửi tư vấn tới khi nhận lại giải pháp, để yêu cầu tư vấn luôn khớp với ba giải pháp đang hiển thị.
// Mọi chỗ (khi khách sửa, khi kết quả về, khi gửi tư vấn lỗi) dùng chung một điều kiện so khớp, nên phản hồi về muộn không mở khoá nhầm.
function currentInputKey() {
  return JSON.stringify([textBox.value, selectedChoices()]);
}

function inputIsStale() {
  return lastSolutions.length > 0 && currentInputKey() !== resultInputKey;
}

function refreshLeadState() {
  if (!lastSolutions.length || !leadForm.isConnected) return;
  if (leadSending) {
    leadButton.disabled = true;
    if (inputIsStale()) leadError.textContent = 'Nội dung đã thay đổi. Vui lòng bấm Nhận giải pháp để cập nhật đề xuất trước khi gửi yêu cầu tư vấn.';
    else if (leadError.textContent === 'Nội dung đã thay đổi. Vui lòng bấm Nhận giải pháp để cập nhật đề xuất trước khi gửi yêu cầu tư vấn.') leadError.textContent = '';
  } else if (inputIsStale()) {
    leadButton.disabled = true;
    leadError.textContent = 'Nội dung đã thay đổi. Vui lòng bấm Nhận giải pháp để cập nhật đề xuất trước khi gửi yêu cầu tư vấn.';
  } else if (leadError.textContent === 'Nội dung đã thay đổi. Vui lòng bấm Nhận giải pháp để cập nhật đề xuất trước khi gửi yêu cầu tư vấn.') {
    leadButton.disabled = false;
    leadError.textContent = '';
  } else {
    leadButton.disabled = false;
  }
}

choicesBox.addEventListener('change', () => { updateSelectedCount(); refreshLeadState(); });
textBox.addEventListener('input', refreshLeadState);

fetch('/questions').then((response) => response.json()).then((list) => {
  list.forEach((item) => {
    const label = element('label', 'choice');
    const input = element('input');
    input.type = 'checkbox';
    input.value = item.number;
    label.append(input, element('span', 'choice-text', item.question));
    choicesBox.append(label);
  });
  submitButton.disabled = false;
}).catch(() => { errorBox.textContent = 'Không tải được danh sách tình huống. Vui lòng tải lại trang.'; });
