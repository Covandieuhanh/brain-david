// BỘ NHẬN DIỆN CHUNG — vị trí cố định của kênh cho MỌI loại video (David chốt 08/11/2026: "các loại có những tiêu chuẩn giống nhau,
// chỉ motion graphics là tuỳ loại, tuỳ cảnh"). Một nguồn: mẫu 1 video, podcast, ghép vlog, highlight đều đọc ở đây.
// Bảng giải thích: shared-identity.md. Sửa vị trí → sửa ở đây, rồi chụp kiểm cả khung ngang lẫn dọc.
export const frame = (width, height) => {
  const isVertical = height > width;
  const safe = isVertical
    ? {left: 70, right: 180, top: 210, bottom: 1420}                  // dọc 1080×1920: chừa nút + chữ của Reels/TikTok
    : {left: Math.round(width * 0.05), right: Math.round(width * 0.05), top: Math.round(height * 0.05), bottom: Math.round(height * 0.95)};   // ngang: title safe SMPTE 90 % (lề 5 %)
  const brandTop = isVertical ? 228 : safe.top;                                // dấu góc ● DAVID │ chủ đề, góc trên trái
  const timeline = isVertical ? {y: 1386, height: 30} : {y: Math.round(height * 0.95) - 30, height: 30}; // thanh thời gian = đáy vùng an toàn (ngang: sát đáy, 92–95 %)
  return {
    isVertical, width, height, safe,
    brand: {left: safe.left, top: brandTop, bottom: brandTop + 64},   // mọi lớp phủ góc trên phải nằm dưới brand.bottom
    timeline: {...timeline, left: safe.left, right: width - safe.right},
    captionBottom: isVertical ? 1374 : timeline.y - 14,                                    // đáy phụ đề ngay trên thanh thời gian (= podcast-frame.js PODCAST_FRAME.captionBottom)
  };
};
// VIDEO DỌC NGẮN (Reels / TikTok / Shorts — David chốt 10/11/2026): KHÔNG thanh thời gian, KHÔNG thẻ cuối, màn chốt hiện chữ trên khung hình
// (không thu nhỏ video) để video kết ở chữ cuối và tự lặp. Dọc + (ép ngắn | ≤ 90 s). Video ngang / dọc dài giữ nguyên bộ nhận diện.
export const isShortVertical = (width, height, durationSeconds, forceShort) => height > width && (!!forceShort || (durationSeconds > 0 && durationSeconds <= 90));
export const minutesSeconds = (seconds) => `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, '0')}`;
