// Cảnh hình ngang phủ kín khung xuất (loại cảnh 'wideClip').
// Dùng khi video xuất khung ngang (kể cả chế độ pillar) và có một đoạn quay ngang minh hoạ, ví dụ quay màn hình máy tính:
// đoạn đó chiếm trọn khung 16:9 thay vì bị thu vào cột giữa. Tiếng vẫn lấy từ video nguồn chính, nên clip luôn tắt tiếng.
// Thuộc tính: video = tên tệp trong motion/public (đã làm mờ vùng riêng tư), from = giây của tệp đó ở khung đầu tiên của cảnh.
// Vào và ra bằng cắt cứng, không hiệu ứng chuyển, để điểm nối giống cảnh quay thật. Phụ đề vẫn chạy ở lớp trên cùng.
import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile} from 'remotion';
import {secondsToFrames} from '../scenes';
import {OUT} from '../layout';

export const WideClip = ({video, from = 0, position = '50% 50%'}) => (
  <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
    <OffthreadVideo src={staticFile(video)} trimBefore={secondsToFrames(from)} muted
      style={{width: OUT.width, height: OUT.height, objectFit: 'cover', objectPosition: position}} />
  </AbsoluteFill>
);
