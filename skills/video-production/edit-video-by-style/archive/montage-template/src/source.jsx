import React from 'react';
import {Composition} from 'remotion';
import {Show} from './show';
import * as editDecisionList from './cut-list';
import {FPS, HEIGHT, TOTAL, WIDTH, secondsToFrames} from './cut-list';
import {isShortVertical} from './library/brand-identity';

// Thẻ cuối dẫn về bản đầy đủ (END_CARD trong cut-list.js) nối thêm sau TOTAL
const endCardSeconds = editDecisionList.END_CARD && (editDecisionList.END_CARD_ON ?? !isShortVertical(WIDTH, HEIGHT, TOTAL, editDecisionList.SHORT || editDecisionList.HIGHLIGHTS)) ? (editDecisionList.END_CARD.durationSeconds || 1.8) : 0;

export const Root = () => <Composition id="show" component={Show} fps={FPS} width={WIDTH} height={HEIGHT} durationInFrames={secondsToFrames(TOTAL + endCardSeconds)} />;
