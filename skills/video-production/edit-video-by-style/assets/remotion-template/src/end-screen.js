// Có thẻ cuối hay không (source.jsx + render-layers.mjs cùng đọc): highlight podcast → thẻ dẫn về bản đầy đủ (highlights.js endcard);
// mọi video khác → thẻ cuối NHẬN DIỆN (chủ đề + tên kênh brand.json), cần project.topic hoặc STAGE.title (người dùng chốt 2026-11-04)
import project from './projects.js';
import HIGHLIGHTS from './highlights.js';
import {STAGE} from './scenes.js';
import {SHORT_VERTICAL} from './progress-bar.js';   // video dọc ngắn: không thẻ cuối (David chốt 10/11/2026) — chỉ định thủ công project.endCard = true

export const END_CARD_ON = (project.endCard ?? !SHORT_VERTICAL) && (HIGHLIGHTS ? !!(project.podcast && HIGHLIGHTS.endCard) : !!(project.topic || (STAGE && STAGE.title)));
