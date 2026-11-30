import { registerRoot, Composition } from 'remotion';
import React from 'react';
import { Intro, TOTAL_FRAMES } from './intro';

const Root = () => (
  <>
    <Composition id="IntroHorizontal" component={Intro} durationInFrames={TOTAL_FRAMES} fps={30} width={1920} height={1080} />
  </>
);
registerRoot(Root);
