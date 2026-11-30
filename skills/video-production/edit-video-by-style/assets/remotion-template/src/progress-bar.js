// THANH THỜI GIAN ở đáy (David chốt 08/11/2026): người xem biết video đang ở phút nào, còn bao lâu.
// Video DỌC NGẮN thì TẮT (David chốt 10/11/2026: nền tảng đã có thanh riêng, "còn 0:20" khiến người xem lướt đi). Chỉ định thủ công: project.timelineBar = true|false.
import project from './projects.js';
import HIGHLIGHTS from './highlights.js';
import PROFILE from './profile.json' with {type: 'json'};   // có `with`: render-layers.mjs (Node 24) nạp được qua end-screen.js, webpack cũng nhận
import {IS_PODCAST} from './podcast-frame.js';
const CAPTION_PROFILE = PROFILE.captions || {};
export const SHORT = project.short ?? (!!HIGHLIGHTS || (project.height > project.width && (IS_PODCAST || (project.duration > 0 && project.duration <= (CAPTION_PROFILE.short_max_seconds ?? 90)))));
export const SHORT_VERTICAL = project.height > project.width && SHORT;   // video dọc ngắn: không thanh, không thẻ cuối, màn chốt trên hình
export const TIMELINE_BAR_ON = project.timelineBar ?? !SHORT_VERTICAL;
