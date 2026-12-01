// Có lớp kết ghép sau video hay không (source.jsx + render-layers.mjs cùng đọc).
// Không video nào có thẻ cuối (không thẻ nhận diện chủ đề kèm DAVID, không thẻ dẫn bản đầy đủ): video kết ở màn chốt nguyên văn
// (David xác nhận hai lần 01/12/2026: "bỏ hết nhé. các loại video bây giờ đều chung 1 quy trình rồi mà").
// Chỉ còn màn kết YouTube (project.youtubeEndSeconds lớn hơn 5 giây, video dài đăng YouTube), không áp dụng cho highlight và video dọc ngắn.
import project from './projects.js';
import HIGHLIGHTS from './highlights.js';
import {SHORT_VERTICAL} from './progress-bar.js';

export const END_CARD_ON = !HIGHLIGHTS && !SHORT_VERTICAL && project.youtubeEndSeconds > 5;
