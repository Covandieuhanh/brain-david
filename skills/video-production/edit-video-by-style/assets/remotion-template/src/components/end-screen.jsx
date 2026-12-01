// Lớp kết ghép SAU video (export-final.py ghép tệp end-card.mp4): chỉ còn màn kết YouTube chừa chỗ 2 video và nút đăng ký.
// Không còn thẻ cuối nhận diện hay thẻ dẫn bản đầy đủ (David xác nhận hai lần 01/12/2026: "bỏ hết nhé").
import React from 'react';
import {STAGE} from '../scenes';
import project from '../projects.js';
import BRAND from '../library/brand.json';
import {YoutubeEndScreen} from '../library/youtube-end-screen';

export const EndCard = () => {
  const topic = project.topic || (STAGE && STAGE.title) || '';
  // Lịch phát do David đưa (project.schedule hoặc STAGE.schedule, ví dụ 'Tập mới mỗi thứ 6'); Claude không tự đặt.
  const schedule = project.schedule || (STAGE && STAGE.schedule) || '';
  return <YoutubeEndScreen name={BRAND.name} topic={topic} schedule={schedule} start={0} />;
};
