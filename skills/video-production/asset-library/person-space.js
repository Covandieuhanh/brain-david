// CHỖ TRỐNG QUANH NGƯỜI (David chốt 08/11/2026: graphic KHÔNG được đè hay làm mờ bất kỳ nhân vật nào; bám người đang nói)
// Đọc một mục faces.js (face-position.py): people[] = mọi người trong khung, speaking = người đang nói.
// Trả về các khoảng ngang trống ở độ cao mặt, sau zoom nếu có. Mỗi người chiếm [left − đệm, right + đệm] (đệm = tai, tóc, tay, khoảng thở).
import project from '../projects.js';
import {SAFE} from '../theme';

const WIDTH = project.width, HEIGHT = project.height;
const PADDING_RATIO = 0.55;   // đệm mỗi bên = 0,55 × bề rộng mặt (gồm tai, tóc, tay khua)

// toạ độ sau zoom (cùng công thức export-final.py: khung zoom canh giữa người đang nói, kẹp trong khung)
export const zoomBox = (face, zoom = 1) => {
  if (!zoom || zoom <= 1.001) return (person) => person;
  const x0 = Math.max(0, Math.min(1 - 1 / zoom, face.centerX - 0.5 / zoom)), y0 = Math.max(0, Math.min(1 - 1 / zoom, face.centerY - 0.5 / zoom));
  return (person) => ({...person, centerX: (person.centerX - x0) * zoom, centerY: (person.centerY - y0) * zoom, width: person.width * zoom, height: person.height * zoom,
    left: (person.left - x0) * zoom, right: (person.right - x0) * zoom, top: (person.top - y0) * zoom, bottom: (person.bottom - y0) * zoom});
};

// mọi người (px), xếp trái → phải; mục mặt cũ (một mặt) vẫn chạy
export const people = (face, zoom = 1) => {
  const applyZoom = zoomBox(face, zoom);
  const detected = face.people && face.people.length ? face.people
    : [{...face, left: face.left ?? face.centerX - face.width / 2, right: face.right ?? face.centerX + face.width / 2, top: face.centerY - face.height / 2, bottom: face.centerY + face.height / 2, speaking: true}];
  return detected.map((person) => applyZoom(person)).map((person) => ({...person, leftEdge: (person.left - person.width * PADDING_RATIO) * WIDTH, rightEdge: (person.right + person.width * PADDING_RATIO) * WIDTH}))
    .sort((left, right) => left.centerX - right.centerX);
};

// khoảng trống ngang giữa / quanh mọi người, kèm người đứng sát hai bên
export const gaps = (personList) => {
  const out = [];
  let x = SAFE.left, previous = null;
  for (const person of personList) {
    if (person.leftEdge - x > 0) out.push({x0: x, x1: person.leftEdge, width: person.leftEdge - x, left: previous, right: person});
    x = Math.max(x, person.rightEdge); previous = person;
  }
  if (WIDTH - SAFE.right - x > 0) out.push({x0: x, x1: WIDTH - SAFE.right, width: WIDTH - SAFE.right - x, left: previous, right: null});
  return out;
};

// chọn chỗ cho một graphic bám người `target` (mặc định người đang nói). `neededWidth` = bề rộng cần ở cỡ đẹp, `minimumWidth` = ở cỡ nhỏ nhất
// còn đọc tốt. Thứ tự: khoảng sát người đó đủ cỡ đẹp → khoảng sát người đó đủ cỡ nhỏ (chữ nhỏ lại nhưng vẫn đúng người)
// → khoảng rộng nhất. Trả {x0, x1, w, oppositeSide: 'left'|'right'} — oppositeSide = graphic nằm bên nào của người bám.
export const choosePlace = (personList, neededWidth, target, minimumWidth = neededWidth) => {
  const targetPerson = target || personList.find((person) => person.speaking) || personList[0];
  const gapList = gaps(personList);
  const adjacent = gapList.filter((gap) => gap.left === targetPerson || gap.right === targetPerson).sort((first, second) => second.width - first.width);
  const gap = adjacent.find((gap) => gap.width >= neededWidth) || adjacent.find((gap) => gap.width >= minimumWidth)
    || [...gapList].sort((first, second) => second.width - first.width)[0] || {x0: SAFE.left, x1: WIDTH - SAFE.right, width: WIDTH - SAFE.left - SAFE.right};
  return {...gap, oppositeSide: gap.right === targetPerson ? 'left' : 'right', anchoredPerson: targetPerson};
};

// người được bám: props.anchor = 'left' | 'right' | số thứ tự; mặc định người đang nói
export const anchoredPerson = (personList, anchor) =>
  anchor === 'left' ? personList[0] : anchor === 'right' ? personList[personList.length - 1] : typeof anchor === 'number' ? personList[anchor] : (personList.find((person) => person.speaking) || personList[0]);
