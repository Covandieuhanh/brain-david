// Điểm vào Remotion của khuôn clip sự kiện: một thành phần duy nhất, khung và thời lượng đọc từ plan.json.
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import './fonts';
import './event-fonts';
import {EventHighlight, FPS, TOTAL_FRAMES} from './event-highlight';
import plan from './plan.json';

const Root = () => (
  <Composition id="event-highlight" component={EventHighlight} durationInFrames={TOTAL_FRAMES} fps={FPS} width={plan.width} height={plan.height} />
);
registerRoot(Root);
