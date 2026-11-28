import React from 'react';
import {Composition} from 'remotion';
import {Show} from './show';
import * as EDL from './cut-list';
import {FPS, H, TOTAL, W, fr} from './cut-list';
import {nganDoc} from './library/brand-identity';

// Thẻ cuối dẫn về bản đầy đủ (ENDCARD trong cut-list.js) nối thêm sau TOTAL
const END = EDL.ENDCARD && (EDL.THE_CUOI ?? !nganDoc(W, H, TOTAL, EDL.SHORT || EDL.HL)) ? (EDL.ENDCARD.len || 1.8) : 0;

export const Root = () => <Composition id="show" component={Show} fps={FPS} width={W} height={H} durationInFrames={fr(TOTAL + END)} />;
